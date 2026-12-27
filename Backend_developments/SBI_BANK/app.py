from flask import Flask, render_template, request, redirect, session
from db import get_connection

app = Flask(__name__)
app.secret_key = "secretkey123"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"].strip().lower()

        conn = get_connection()
        cursor = conn.cursor()

        result = cursor.execute(
            "SELECT customer_name FROM SBI_Bank WHERE customer_name=?",
            (name,)
        ).fetchone()

        if result:
            return "Account already exists"

        cursor.execute(
            "INSERT INTO SBI_Bank (customer_name, balance) VALUES (?,?)",
            (name,0)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        name = request.form["name"].strip().lower()

        conn = get_connection()
        cursor = conn.cursor()

        result = cursor.execute(
            "SELECT balance FROM SBI_Bank WHERE customer_name=?",
            (name,)
        ).fetchone()

        conn.close()

        if result:
            session["user"] = name
            return redirect("/dashboard")
        else:
            return "User not found"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    conn = get_connection()
    cursor = conn.cursor()

    result = cursor.execute(
        "SELECT balance FROM SBI_Bank WHERE customer_name=?",
        (session["user"],)
    ).fetchone()

    conn.close()

    balance = result[0]

    return render_template("dashboard.html",balance=balance)


@app.route("/deposit", methods=["POST"])
def deposit():

    amount = float(request.form["amount"])

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE SBI_Bank SET balance = balance + ? WHERE customer_name=?",
        (amount,session["user"])
    )

    conn.commit()
    conn.close()

    return redirect("/dashboard")


@app.route("/withdraw", methods=["POST"])
def withdraw():

    amount = float(request.form["amount"])

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE SBI_Bank SET balance = balance - ? WHERE customer_name=?",
        (amount,session["user"])
    )

    conn.commit()
    conn.close()

    return redirect("/dashboard")


@app.route("/logout")
def logout():

    session.pop("user",None)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)