from flask import Flask

# Create Flask application (WSGI Application)
app = Flask(__name__)

# Home Route
@app.route("/")
def welcome():
    return "Welcome to the Best Flask Course"

# Index Route
@app.route("/index")
def index():
    return "Welcome to Index Page"


if __name__ == "__main__":
    app.run(debug=True)
    from flask import Flask

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to the Best Flask Course"

@app.route("/index")
def index():
    return "Welcome to Index Page"


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",  # localhost
        port=5000,         # default Flask port
        debug=True         # auto-reload on code changes
    )