
import os
from functools import wraps

from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]

PIN_HASH = os.getenv("BIRTHDAY_PIN_HASH", "")


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if not session.get("unlocked"):
            return redirect(url_for("home"))
        return function(*args, **kwargs)
    return wrapper


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        pin = request.form.get("pin", "")

        if len(pin) == 4 and pin.isdigit() and PIN_HASH and check_password_hash(PIN_HASH, pin):
            session["unlocked"] = True
            return redirect(url_for("welcome"))

        flash("Not quite! Try the secret code again ♡")

    if session.get("unlocked"):
        return redirect(url_for("welcome"))

    return render_template("index.html")


@app.route("/welcome")
@login_required
def welcome():
    return render_template("welcome.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
