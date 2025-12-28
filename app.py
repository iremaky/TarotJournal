from flask import Flask, render_template, request
import json
import random

app = Flask(__name__)

def load_cards():
    try:
        with open('tarot_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []

@app.route("/", methods=["GET", "POST"])
def home():
    selected_card = None
    if request.method == "POST":
        cards = load_cards()
        if cards:
            selected_card = random.choice(cards)
    
    return render_template("index.html", card=selected_card)

if __name__ == "__main__":
    app.run(debug=True)