from flask import Flask, render_template, request, redirect, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "coffee_secret_key"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="coffee_db",
    autocommit=True 
)


# ---------- PAGES ----------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/menu")
def menu():
    return render_template("menu.html")


@app.route("/testimonials")
def testimonials():
    return render_template("testimonials.html")


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


# ---------- CREATE (contact form) ----------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        message = request.form["message"]

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO messages (name, phone, message) VALUES (%s, %s, %s)",
            (name, phone, message)
        )
        flash("Message sent successfully!")
        return redirect("/contact")

    return render_template("contact.html")


# ---------- READ ----------
@app.route("/messages")
def messages():
    cursor = db.cursor(dictionary=True) 
    cursor.execute("SELECT * FROM messages ORDER BY id DESC")
    data = cursor.fetchall()
    return render_template("messages.html", messages=data)


# ---------- UPDATE ----------
@app.route("/read/<int:id>")
def mark_read(id):
    cursor = db.cursor()
    cursor.execute("UPDATE messages SET status = 'Read' WHERE id = %s", (id,))
    return redirect("/messages")


# ---------- DELETE ----------
@app.route("/delete/<int:id>")
def delete(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM messages WHERE id = %s", (id,))
    return redirect("/messages")


if __name__ == "__main__":
    app.run(debug=True)
