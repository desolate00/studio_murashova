from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/works")
def works():
    return render_template("works.html")

@app.route("/cosmetics")
def cosmetics():
    return render_template("cosmetics.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/info")
def info():
    return render_template("info.html")

@app.route("/contacts")
def contacts():
    return render_template("contacts.html")

# if __name__ == "__main__":
#     app.run(debug=True)

if __name__ == "__main__":
    app.run(port=5000, debug=True)