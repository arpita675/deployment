from flask import Flask, render_template, request, redirect, url_for,session
import sqlite3

app = Flask(__name__)
app.secret_key = "revishare_secret_key"

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/browse")
def browse():
    return render_template("browse.html")

@app.route("/upload")
def upload():
    return render_template("upload.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email= request.form["email"]
        password= request.form["password"]

        conn= sqlite3.connect("revishare.db")
        cursor= conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user= cursor.fetchone()

        conn.close()

        if user:
            session["user_id"]= user[0]
            session["full_name"]= user[1]
            session["branch"] = user[5]
            session["semester"] = user[6]

            return redirect(url_for("home"))
        
        else:
            return"Invalid email or password."
        
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name= request.form["full_name"]
        email= request.form["email"]
        password= request.form["password"]
        college= request.form["college"]
        branch= request.form["branch"]
        semester= request.form["semester"]

        conn= sqlite3.connect("revishare.db")
        cursor= conn.cursor()

        try:
            cursor.execute("""
                INSERT INTO users
                (full_name, email, password, college, branch, semester)
                VALUES (?,?,?,?,?,?)
            """, (full_name, email, password, college, branch, semester))

            conn.commit()

        except sqlite3.IntegrityError:
            conn.close()
            return "Email already registered!"
        
        conn.close()

        return redirect(url_for("login"))
    
    return render_template("register.html")

@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("revishare.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT full_name, branch, semester, points FROM users WHERE id=?",
        (session["user_id"],)
    )

    user = cursor.fetchone()
    conn.close()

    return render_template(
        "profile.html",
        full_name=user[0],
        branch=user[1],
        semester=user[2],
        points=user[3]

    )

if __name__ == "__main__":
    app.run(debug=True)