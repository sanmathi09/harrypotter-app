from flask import Flask, render_template, request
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

HOUSE_BY_NAME = {h["name"]: h for h in HOUSES}

HP_API_URL = "https://hp-api.onrender.com/api/characters"

# Each quiz question maps an answer option to a house name.
QUIZ_QUESTIONS = [
    {
        "id": "q1",
        "prompt": "Choose a quality you value most in yourself:",
        "options": [
            ("Bravery", "Gryffindor"),
            ("Ambition", "Slytherin"),
            ("Knowledge", "Ravenclaw"),
            ("Loyalty", "Hufflepuff"),
        ],
    },
    {
        "id": "q2",
        "prompt": "Pick a place you'd rather spend an evening:",
        "options": [
            ("On an adventure outdoors", "Gryffindor"),
            ("Plotting your next big move", "Slytherin"),
            ("Buried in a good book", "Ravenclaw"),
            ("With close friends by the fire", "Hufflepuff"),
        ],
    },
    {
        "id": "q3",
        "prompt": "A friend is in trouble. What do you do first?",
        "options": [
            ("Charge in to help immediately", "Gryffindor"),
            ("Calculate the smartest way to fix it", "Slytherin"),
            ("Research every possible solution", "Ravenclaw"),
            ("Stay by their side no matter what", "Hufflepuff"),
        ],
    },
    {
        "id": "q4",
        "prompt": "What matters most to you in a team?",
        "options": [
            ("Courage under pressure", "Gryffindor"),
            ("Getting results", "Slytherin"),
            ("Clever strategy", "Ravenclaw"),
            ("Everyone pulling together fairly", "Hufflepuff"),
        ],
    },
]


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


@app.route("/sorting-hat", methods=["GET", "POST"])
def sorting_hat():
    if request.method == "POST":
        tally = {"Gryffindor": 0, "Slytherin": 0, "Ravenclaw": 0, "Hufflepuff": 0}
        for question in QUIZ_QUESTIONS:
            chosen_house = request.form.get(question["id"])
            if chosen_house in tally:
                tally[chosen_house] += 1

        winner = max(tally, key=tally.get)
        result_house = HOUSE_BY_NAME[winner]
        return render_template(
            "sorting_result.html", house=result_house, tally=tally
        )

    return render_template("sorting_hat.html", questions=QUIZ_QUESTIONS)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
