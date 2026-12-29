# Secure Login System (Flask + bcrypt + SQLite)
import re
import secrets
import sqlite3

import bcrypt
from flask import Flask, abort, redirect, render_template_string, request, session

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

PAGE = """
<h2>{{ title }}</h2>
<p>{{ msg }}</p>
<form method="post">
  <input type="hidden" name="token" value="{{ session['token'] }}">
  <input name="username" placeholder="Username" required>
  <input name="password" type="password" placeholder="Password" required>
  <button>{{ title }}</button>
</form>
<a href="/register">Register</a> | <a href="/">Login</a>
"""


def db(query, values=()):
    con = sqlite3.connect("users.db")
    with con:
        row = con.execute(query, values).fetchone()
    con.close()
    return row


@app.before_request
def csrf_protect():
    session.setdefault("token", secrets.token_hex(16))
    if request.method == "POST" and request.form.get("token") != session["token"]:
        abort(403)


@app.route("/register", methods=["GET", "POST"])
def register():
    msg = ""
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"].encode()
        if not re.fullmatch(r"\w{3,20}", user):
            msg = "Username: 3-20 letters, numbers or _"
        elif not 8 <= len(pwd) <= 72:
            msg = "Password: 8-72 characters"
        else:
            try:
                hashed = bcrypt.hashpw(pwd, bcrypt.gensalt())
                db("INSERT INTO users VALUES (?, ?)", (user, hashed))
                msg = "Registered! Now login."
            except sqlite3.IntegrityError:
                msg = "Username already taken"
    return render_template_string(PAGE, title="Register", msg=msg)


@app.route("/", methods=["GET", "POST"])
def login():
    msg = ""
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"].encode()
        row = db("SELECT password FROM users WHERE username = ?", (user,))
        if row and len(pwd) <= 72 and bcrypt.checkpw(pwd, row[0]):
            session.clear()
            session["user"] = user
            return redirect("/home")
        msg = "Wrong username or password"
    return render_template_string(PAGE, title="Login", msg=msg)


@app.route("/home")
def home():
    if "user" not in session:
        return redirect("/")
    return render_template_string(
        '<h2>Welcome {{ session["user"] }}</h2><a href="/logout">Logout</a>')


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


db("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password BLOB)")

if __name__ == "__main__":
    app.run()