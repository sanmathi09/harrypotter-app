from flask import Flask, render_template
import requests

app = Flask(__name__)

# Static house data (used as a fallback so the app still works if the
# external API is unreachable, and to keep the demo fast)
HOUSES = [
    {
        "name": "Gryffindor",
        "colors": "Scarlet and Gold",
        "element": "Fire",
        "animal": "Lion",
        "traits": "Courage, Bravery, Determination",
        "founder": "Godric Gryffindor",
        "icon": "lion.svg",
    },
    {
        "name": "Slytherin",
        "colors": "Green and Silver",
        "element": "Water",
        "animal": "Serpent",
        "traits": "Ambition, Cunning, Leadership",
        "founder": "Salazar Slytherin",
        "icon": "snake.svg",
    },
    {
        "name": "Ravenclaw",
        "colors": "Blue and Bronze",
        "element": "Air",
        "animal": "Eagle",
        "traits": "Wisdom, Wit, Learning",
        "founder": "Rowena Ravenclaw",
        "icon": "eagle.svg",
    },
    {
        "name": "Hufflepuff",
        "colors": "Yellow and Black",
        "element": "Earth",
        "animal": "Badger",
        "traits": "Loyalty, Patience, Fair Play",
        "founder": "Helga Hufflepuff",
        "icon": "badger.svg",
    },
]

HP_API_URL = "https://hp-api.onrender.com/api/characters"


@app.route("/")
def home():
    return render_template("index.html", houses=HOUSES)


@app.route("/houses")
def houses():
    return render_template("houses.html", houses=HOUSES)


@app.route("/characters")
def characters():
    try:
        response = requests.get(HP_API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()[:12]  # first 12 characters, keep page light
    except requests.RequestException:
        data = []
    return render_template("characters.html", characters=data)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
