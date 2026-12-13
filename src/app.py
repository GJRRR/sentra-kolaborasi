import datetime
import os
import redis
from flask import Flask, jsonify

app = Flask(__name__)
BUILD = os.getenv("BUILD_ID", "dev-local")
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)


@app.route("/")
def index():
    return jsonify(
        service="sentra-digital-batam",
        status="running",
        build=BUILD,
        time=datetime.datetime.now().isoformat(timespec="seconds"),
    )


@app.route("/health")
def health():
    try:
        r.ping()
        return jsonify(status="ok", redis="connected"), 200
    except Exception as exc:
        return jsonify(status="degraded", redis=str(exc)), 503


@app.route("/kunjungan")
def kunjungan():
    total = r.incr("sentra:kunjungan")
    return jsonify(kunjungan=total)


if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
    )
