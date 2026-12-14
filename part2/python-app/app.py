from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    student_name = os.environ.get("STUDENT_NAME", "Student")

    return f"""
    <h1>Hello, {student_name}!</h1>
    <p>This is my updated Python Flask application running inside Docker.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
