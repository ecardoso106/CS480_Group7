"""
Kidris Law Offices - D5 lightweight front end (CS 480, Team 7)

Four features, each running SQL live against the group_7 MySQL database:
  1. List page    /cases     every row of the cases table
  2. Search       /clients   clients whose name matches what the user types (QR9, D4 Q11)
  3. Report       /report    each client's most recent payment (QR6, D4 Q10: 3-table join + window function)
  4. Insert form  /payments/new   adds a payment (FKs to cases and client); shows MySQL's error on a violation

"""
import os

import mysql.connector
from flask import Flask, render_template_string, request
from markupsafe import escape

app = Flask(__name__)

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "127.0.0.1"),
    "port": int(os.environ.get("DB_PORT", "3306")),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME", "group_7"),
}


def run_query(sql, params=()):
    """Run a SELECT and return (column names, rows)."""
    conn = mysql.connector.connect(**DB_CONFIG)
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        columns = [d[0] for d in cur.description]
        rows = cur.fetchall()
        cur.close()
        return columns, rows
    finally:
        conn.close()


def run_change(sql, params=()):
    """Run an INSERT/UPDATE/DELETE and commit it."""
    conn = mysql.connector.connect(**DB_CONFIG)
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
        cur.close()
    finally:
        conn.close()


# ---------------------------------------------------------------
# SQL (taken from queries.sql / D4)
# ---------------------------------------------------------------

# Feature 1: list page
SQL_LIST_CASES = """
SELECT case_number, case_type, status, open_date, closed_date, total_fee, receipt_number
FROM cases
ORDER BY case_number
"""

# Feature 2: search (D4 Q11, QR9), parameterized LIKE
SQL_SEARCH_CLIENTS = """
SELECT client_id, name, email
FROM client
WHERE name LIKE %s
ORDER BY name
"""

# Feature 3: report (D4 Q10, QR6), 3-table join + window function with PARTITION BY
SQL_REPORT_RECENT_PAYMENTS = """
SELECT client_id, Client_Name, case_number, case_type, amount, payment_date
FROM (
    SELECT c.client_id, c.name AS Client_Name, p.case_number, ca.case_type,
           p.amount, p.payment_date,
           ROW_NUMBER() OVER (
               PARTITION BY c.client_id
               ORDER BY p.payment_date DESC, p.payment_number DESC
           ) AS Payment_Rank
    FROM client AS c
    JOIN payment AS p ON c.client_id = p.client_id
    JOIN cases AS ca ON p.case_number = ca.case_number
) AS Recent_Payments
WHERE Payment_Rank = 1
ORDER BY client_id
"""

# Feature 4: insert form; payment has FKs to cases and client (C6) and CHECK amount > 0 (C7)
SQL_INSERT_PAYMENT = """
INSERT INTO payment (payment_number, case_number, client_id, amount, payment_date)
VALUES (%s, %s, %s, %s, %s)
"""

SQL_NEXT_PAYMENT_NUMBER = "SELECT COALESCE(MAX(payment_number), 0) + 1 FROM payment"

SQL_LAST_PAYMENTS = """
SELECT payment_number, case_number, client_id, amount, payment_date
FROM payment
ORDER BY payment_number DESC
LIMIT 5
"""


# ---------------------------------------------------------------
# HTML
# ---------------------------------------------------------------

PAGE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Kidris Law Offices - {{ title }}</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 24px; }
    nav a { margin-right: 16px; }
    table { border-collapse: collapse; margin-top: 12px; }
    th, td { border: 1px solid #999; padding: 4px 10px; text-align: left; }
    th { background: #eee; }
    .error { color: #b00020; border: 1px solid #b00020; padding: 8px; margin: 12px 0; }
    .ok { color: #006400; border: 1px solid #006400; padding: 8px; margin: 12px 0; }
    label { display: inline-block; width: 140px; }
    form div { margin: 6px 0; }
    pre { background: #f6f6f6; padding: 8px; font-size: 12px; }
  </style>
</head>
<body>
  <h1>Kidris Law Offices</h1>
  <nav>
    <a href="/cases">1. Cases (list)</a>
    <a href="/clients">2. Search clients</a>
    <a href="/report">3. Report: latest payments</a>
    <a href="/payments/new">4. Add payment</a>
  </nav>
  <h2>{{ title }}</h2>
  {% if message %}<div class="ok">{{ message }}</div>{% endif %}
  {% if error %}<div class="error"><b>Database error:</b> {{ error }}</div>{% endif %}
  {{ body|safe }}
  {% if columns %}
    <p>{{ rows|length }} row(s)</p>
    <table>
      <tr>{% for c in columns %}<th>{{ c }}</th>{% endfor %}</tr>
      {% for r in rows %}
        <tr>{% for v in r %}<td>{{ '' if v is none else v }}</td>{% endfor %}</tr>
      {% endfor %}
    </table>
  {% endif %}
  {% if sql %}<h3>SQL</h3><pre>{{ sql }}</pre>{% endif %}
</body>
</html>
"""


def render(title, body="", columns=None, rows=None, sql=None, message=None, error=None):
    return render_template_string(PAGE, title=title, body=body, columns=columns, rows=rows or [],
                                  sql=sql, message=message, error=error)


def db_error_text(err):
    return f"{err.errno} ({err.sqlstate}): {err.msg}" if getattr(err, "errno", None) else str(err)


# ---------------------------------------------------------------
# Routes
# ---------------------------------------------------------------

@app.route("/")
@app.route("/cases")
def list_cases():
    try:
        columns, rows = run_query(SQL_LIST_CASES)
        return render("All cases", columns=columns, rows=rows, sql=SQL_LIST_CASES)
    except mysql.connector.Error as err:
        return render("All cases", error=db_error_text(err))


@app.route("/clients")
def search_clients():
    name = request.args.get("name", "").strip()
    form = f"""
    <form method="get" action="/clients">
      <label for="name">Client name contains:</label>
      <input id="name" name="name" value="{escape(name)}" placeholder="e.g. Lopez">
      <button type="submit">Search</button>
    </form>
    """
    if not name:
        return render("Search clients", body=form)
    try:
        columns, rows = run_query(SQL_SEARCH_CLIENTS, (f"%{name}%",))
        return render("Search clients", body=form, columns=columns, rows=rows, sql=SQL_SEARCH_CLIENTS)
    except mysql.connector.Error as err:
        return render("Search clients", body=form, error=db_error_text(err))


@app.route("/report")
def report():
    title = "Report: each client's most recent payment (QR6)"
    try:
        columns, rows = run_query(SQL_REPORT_RECENT_PAYMENTS)
        return render(title, columns=columns, rows=rows, sql=SQL_REPORT_RECENT_PAYMENTS)
    except mysql.connector.Error as err:
        return render(title, error=db_error_text(err))


@app.route("/payments/new", methods=["GET", "POST"])
def add_payment():
    title = "Add a payment"
    message = error = None
    values = {k: request.form.get(k, "").strip() for k in
              ("payment_number", "case_number", "client_id", "amount", "payment_date")}

    if request.method == "POST":
        try:
            run_change(SQL_INSERT_PAYMENT, (
                values["payment_number"] or None,
                values["case_number"] or None,
                values["client_id"] or None,
                values["amount"] or None,
                values["payment_date"] or None,
            ))
            message = f"Payment {values['payment_number']} added."
            values = {k: "" for k in values}
        except mysql.connector.Error as err:
            error = db_error_text(err)

    try:
        next_number = run_query(SQL_NEXT_PAYMENT_NUMBER)[1][0][0]
        columns, rows = run_query(SQL_LAST_PAYMENTS)
    except mysql.connector.Error as err:
        return render(title, error=db_error_text(err))

    def field(name, label, kind="text", placeholder=""):
        val = escape(values[name])
        return (f'<div><label for="{name}">{label}</label>'
                f'<input id="{name}" name="{name}" type="{kind}" value="{val}" placeholder="{placeholder}"></div>')

    body = f"""
    <form method="post" action="/payments/new">
      {field("payment_number", "Payment number", placeholder=f"next free: {next_number}")}
      {field("case_number", "Case number", placeholder="e.g. 1001")}
      {field("client_id", "Client ID", placeholder="e.g. 1")}
      {field("amount", "Amount", placeholder="e.g. 250.00")}
      {field("payment_date", "Payment date", kind="date")}
      <button type="submit">Add payment</button>
    </form>
    <p>Try a case number that does not exist (e.g. 9999), an amount of 0, or a payment number
    that is already used to see the database reject the row.</p>
    <h3>5 most recent payments</h3>
    """
    return render(title, body=body, columns=columns, rows=rows, sql=SQL_INSERT_PAYMENT,
                  message=message, error=error)


if __name__ == "__main__":
    # Port 5001 because macOS uses 5000 for AirPlay Receiver
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5001")), debug=True)