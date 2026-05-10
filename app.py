from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    nama = "SAHRATU AZELIA SITUMORANG"
    return render_template("index.html", nama=nama)

@app.route("/galery")
def gallery():
    photos = ["azelia.jpeg", "azelia2.jpeg", "azelia3.jpeg"]
    return render_template("galery.html", photos=photos)

if __name__ == "__main__":
    app.run(debug=True)