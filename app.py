from flask import Flask, request
import sqlite3

app = Flask(__name__)
app.secret_key = "123456"

@app.route("/")
def home():
    return "Welcome to Demo Login App"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()

        if result:
            return "Login Successful"
        else:
            return "Invalid Credentials"

    return '''
        <h2>Login Form</h2>
        <form method="post">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="text" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)