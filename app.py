from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>The Name Is EL-Dorado and I made it!</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)