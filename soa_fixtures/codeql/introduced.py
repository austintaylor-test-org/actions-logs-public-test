# INTENTIONALLY VULNERABLE, INERT TEST FIXTURE for Security Overview (SOA) analytics.
# It exists only so CodeQL reports real pull-request alerts for screenshots.
# Never imported, installed, executed, or deployed. Not application code.
# Scenario: merged with alerts still open ("introduced").
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/orders")
def orders():
    customer = request.args.get("customer")
    conn = sqlite3.connect("fixture.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders WHERE customer = '%s'" % customer)
    return str(cursor.fetchall())


@app.route("/ping")
def ping():
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)
