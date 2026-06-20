# app.py — The main Flask application for the Climate Temperature Tracker
#
# HOW FLASK WORKS (quick overview):
#   - Flask maps URL paths to Python functions using @app.route decorators.
#   - When a browser visits a URL, Flask calls the matching function and
#     sends whatever it returns back as the HTTP response.
#   - render_template() fills in an HTML file (in the /templates folder)
#     with dynamic Python data and returns the final HTML string.

import sqlite3                          # Built-in Python library for SQLite
from flask import Flask, render_template, request, redirect, url_for

# --------------------------------------------------------------------------
# App setup
# --------------------------------------------------------------------------

app = Flask(__name__)  # Create the Flask application. __name__ tells Flask
                       # where to look for templates and static files.

DATABASE = "climate.db"  # Path to our SQLite database file on disk


# --------------------------------------------------------------------------
# Database helper
# --------------------------------------------------------------------------

def get_db_connection():
    """
    Opens a connection to the SQLite database and returns it.

    sqlite3.connect() creates the file if it doesn't exist yet.
    Setting row_factory = sqlite3.Row makes rows behave like dicts,
    so we can do row["city"] instead of row[1].
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row   # Access columns by name, not index
    return conn


# --------------------------------------------------------------------------
# Route 1 — GET /
# Shows the main page with all readings and the chart.
# --------------------------------------------------------------------------

@app.route("/")                         # Maps the root URL "/" to this function
def index():
    """
    Fetch every reading from the database, then render the HTML template.

    Steps:
      1. Open a DB connection.
      2. Run a SELECT query — ORDER BY date ASC so the chart is chronological.
      3. Close the connection (important! avoids resource leaks).
      4. Pass the rows to the template as a Python variable called "readings".
    """
    conn = get_db_connection()

    # Execute a SQL query. fetchall() returns a list of Row objects.
    readings = conn.execute(
        "SELECT id, city, temperature, date FROM readings ORDER BY date ASC"
    ).fetchall()

    conn.close()  # Always close the connection when you're done

    # render_template() looks for "index.html" inside the /templates folder.
    # Any keyword arguments (readings=readings) become variables in the template.
    return render_template("index.html", readings=readings)


# --------------------------------------------------------------------------
# Route 2 — POST /submit
# Receives the form data and saves a new reading to the database.
# --------------------------------------------------------------------------

@app.route("/submit", methods=["POST"])  # Only accept POST requests here
def submit():
    """
    Handle the form submission from the HTML page.

    Flask puts incoming form fields in the request.form dict.
    We insert a new row, then redirect back to "/" so the user
    sees the updated chart (the "Post/Redirect/Get" pattern).
    """

    # request.form is a dict-like object with the HTML <input> name attributes
    city        = request.form["city"]
    temperature = request.form["temperature"]
    date        = request.form["date"]

    # Basic validation — don't save if any field is empty
    if not city or not temperature or not date:
        return "All fields are required!", 400  # 400 = Bad Request

    conn = get_db_connection()

    # Use parameterised queries (the ? placeholders) to prevent SQL injection.
    # NEVER build SQL strings with f-strings or + concatenation!
    conn.execute(
        "INSERT INTO readings (city, temperature, date) VALUES (?, ?, ?)",
        (city, float(temperature), date)   # cast temperature to float for safety
    )

    conn.commit()   # Write the change to disk (SQLite requires an explicit commit)
    conn.close()

    # redirect() + url_for() sends the browser to the GET "/" route.
    # This prevents the browser from re-submitting the form on refresh.
    return redirect(url_for("index"))


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------

if __name__ == "__main__":
    # debug=True enables auto-reload on code changes and shows detailed errors.
    # NEVER use debug=True in production!
    app.run(debug=True)
