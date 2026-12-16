from flask import Flask, abort, render_template

app = Flask(__name__)

posts = [
    {"id": 1, "name": "太郎", "body": "はじめまして", "created_at": "2026-12-09 13:00"},
    {"id": 2, "name": "花子", "body": "はい、はじめまして", "created_at": "2026-12-09 13:05"},
]


@app.route("/")
def index():
    return render_template("index.html", posts=posts)


@app.route("/posts/<int:post_id>")
def detail(post_id):
    for post in posts:
        if post["id"] == post_id:
            return render_template("detail.html", post=post)
    abort(404)


if __name__ == "__main__":
    app.run(port=8000, debug=True)
