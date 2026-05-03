from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "default_secure_key")

@app.route("/")
def home():
    return "Welcome to Secure Demo Login App"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            return "Username and password are required"

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        query = "SELECT * FROM users WHERE username=? AND password=?"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()
        conn.close()

        if result:
            return "Login Successful"
        else:
            return "Invalid Credentials"

    return '''
        <h2>Secure Login Form</h2>
        <form method="post">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=False)