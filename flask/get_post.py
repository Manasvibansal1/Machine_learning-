from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return "<h2>Welcome to Flask Course</h2>"


# Index Page
@app.route("/index")
def index():
    return "<h2>Welcome to Index Page</h2>"


# GET and POST Example
@app.route("/form", methods=["GET", "POST"])
def form():

    if request.method == "POST":
        name = request.form["name"]
        return f"<h2>Hello {name}</h2>"

    return render_template("form.html")


if __name__ == "__main__":
    app.run(debug=True)