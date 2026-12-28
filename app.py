from flask import Flask, render_template, request
import requests
import random

app = Flask(__name__)

SPELLS_API = "https://hp-api.onrender.com/api/spells"
CHAR_API = "https://hp-api.onrender.com/api/characters"

@app.route('/')
def home():
    # Fetch random spell of the day
    spells = requests.get(SPELLS_API).json()
    spell_of_day = random.choice(spells)
    return render_template('index.html', spell_of_day=spell_of_day, result=None)

@app.route('/search', methods=['POST'])
def search():
    query = request.form['query'].lower()
    type_ = request.form['type']

    if type_ == 'character':
        url = CHAR_API
    else:
        url = SPELLS_API

    response = requests.get(url)
    data = response.json()

    result = None
    for item in data:
        name = item.get('name', '').lower()
        if query in name:
            result = item
            break

    if not result:
        result = {"error": "🧙‍♂️ No results found! Even Dumbledore couldn’t find that one."}

    spells = requests.get(SPELLS_API).json()
    spell_of_day = random.choice(spells)

    return render_template('index.html', result=result, spell_of_day=spell_of_day)

if __name__ == "__main__":
    app.run(debug=True)
