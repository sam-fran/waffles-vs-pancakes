from flask import Flask, send_from_directory

app = Flask(__name__)

pancakes = 0
waffles = 0

@app.route("/")
def index():
    return send_from_directory("./", "index.html")

@app.route("/favicon.svg")
def favicon():
    return send_from_directory("./", "favicon.svg")

@app.route("/counts")
def counts():
    return {
        "pancakes" : pancakes,
        "waffles" : waffles
    }

@app.route("/add_waffle")
def add_waffles():
    global waffles
    waffles += 1
    return ""

@app.route("/add_pancake")
def add_pancakes():
    global pancakes
    pancakes += 1
    return ""


if __name__ == "__main__":
    app.run(debug=True)