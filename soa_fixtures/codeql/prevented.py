# INTENTIONALLY VULNERABLE, INERT TEST FIXTURE for Security Overview (SOA) analytics.
# It exists only so CodeQL reports real pull-request alerts for screenshots.
# Never imported, installed, executed, or deployed. Not application code.
# Scenario: alerts fixed on the PR branch before merge ("prevented").
import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)
REPORT_DIR = "/srv/fixture-reports"


@app.route("/users")
def users():
    name = request.args.get("name")
    conn = sqlite3.connect("fixture.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
    return str(cursor.fetchall())


@app.route("/report")
def report():
    filename = request.args.get("file")
    path = os.path.normpath(os.path.join(REPORT_DIR, filename))
    if not path.startswith(REPORT_DIR + os.sep):
        return "invalid file", 400
    with open(path) as f:
        return f.read()
