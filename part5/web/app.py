from flask import Flask
import redis
import os

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.environ.get("REDIS_HOST", "redis"),
    port=int(os.environ.get("REDIS_PORT", 6379)),
    decode_responses=True
)

@app.route("/")
def home():
    visits = redis_client.incr("visits")

    return f"""
    <h1>Docker Compose Guestbook</h1>
    <h2>Welcome!</h2>
    <p>This page has been visited {visits} times.</p>
    <p>Refresh the page to increase the visit count.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
