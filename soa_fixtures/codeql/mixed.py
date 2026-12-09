# INTENTIONALLY VULNERABLE, INERT TEST FIXTURE for Security Overview (SOA) analytics.
# It exists only so CodeQL reports real pull-request alerts for screenshots.
# Never imported, installed, executed, or deployed. Not application code.
# Scenario: one alert fixed before merge, one left open ("mixed").
import os
import subprocess

from flask import Flask, request

app = Flask(__name__)
EXPORT_DIR = "/srv/fixture-exports"


@app.route("/lookup")
def lookup():
    domain = request.args.get("domain")
    return subprocess.check_output("nslookup " + domain, shell=True)


@app.route("/export")
def export():
    name = request.args.get("name")
    with open(os.path.join(EXPORT_DIR, name)) as f:
        return f.read()
