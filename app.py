from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
jobs = load()


@app.get("/jobs")
def get_jobs():
    return jsonify(
        search(
            jobs,
            city=request.args.get("city"),
            role_contains=request.args.get("q"),
            fresher_only=True,
        )
    )