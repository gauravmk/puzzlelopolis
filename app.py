import os
from flask import Flask, request, render_template, send_from_directory

app = Flask(__name__, static_url_path='/static')

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/meetup")
def meetup():
    return render_template('meetup.html', title="Meetup", description="Join us for the first Puzzlelopolis meetup on Dec 13th from 4-6pm.")

@app.route("/support")
def support():
    return render_template('support.html', title="Support", description="Puzzlelopolis depends on support for puzzlers like you.")

@app.route('/archives/<path:path>')
def archives(path):
    return send_from_directory('archives', path)

@app.route('/answers/<path:path>')
def answers(path):
    return send_from_directory('answers', path)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=os.environ.get("PORT", 5000), debug=os.environ.get("FLASK_DEBUG", "0") == "1")
