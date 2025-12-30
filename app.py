from flask import Flask, render_template, request, jsonify
import json
import random
import os
import re
from groq import Groq
from datetime import datetime

app = Flask(__name__)

# API Key -
GROQ_API_KEY = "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"

try:
    client = Groq(api_key=GROQ_API_KEY)
except:
    client = None

def load_cards():
    try:
        base_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_path, 'tarot_data.json')
        with open(file_path, 'r', encoding='utf-8') as f: return json.load(f)
    except: return []

def yapay_zekaya_yorumlat(gecmis, simdi, gelecek, user_info):
    name = user_info.get('name', 'Stranger')
    birth_date = user_info.get('birth', '')
    gender = user_info.get('gender', 'not specified')

    # Cinsiyete özel İngilizce hitap kütüphanesi
    if gender == "kadın":
        hitaplar = "dear, darling, love, sweetie, my lady"
    elif gender == "erkek":
        hitaplar = "my friend, buddy, sir, mate, gentleman"
    else:
        hitaplar = "dear, my friend, seeker of truth"

    prompt = (
        f"You are a world-renowned, mystical, and incredibly talkative Tarot Reader. "
        f"Your language is strictly ENGLISH. "
        f"User Name: {name}. Birth Date: {birth_date}. Gender: {gender}. "
        f"INSTRUCTIONS:\n"
        f"1. Be charismatic! Use terms like {name} and {hitaplar} randomly. "
        f"2. For male users, use respectful and friendly terms like 'my friend', 'sir', or 'buddy'. Avoid 'bro' or 'kanka'.\n"
        f"3. Analyze the birth date deeply. Connect their zodiac energy or life path number with the cards.\n"
        f"4. Your interpretations must be very long, detailed, and story-like. Use an elegant and mystical tone.\n\n"
        f"CARDS:\n"
        f"1. PAST: {gecmis['name']} ({gecmis['meaning']})\n"
        f"2. PRESENT: {simdi['name']} ({simdi['meaning']})\n"
        f"3. FUTURE: {gelecek['name']} ({gelecek['meaning']})\n\n"
        f"RETURN ONLY JSON FORMAT:\n"
        f"{{\n"
        f"  \"card1_desc\": \"Formal definition of {gecmis['name']}\",\n"
        f"  \"card1_comment\": \"Detailed past and personality analysis interpretation...\",\n"
        f"  \"card2_desc\": \"Formal definition of {simdi['name']}\",\n"
        f"  \"card2_comment\": \"Current situation and energy interpretation...\",\n"
        f"  \"card3_desc\": \"Formal definition of {gelecek['name']}\",\n"
        f"  \"card3_comment\": \"Future predictions and guidance...\",\n"
        f"  \"summary\": \"A very long, sincere, and mystical closing summary personalized for {name}.\"\n"
        f"}}"
    )

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a professional English-speaking Tarot reader. Output strictly JSON."},
                {"role": "user", "content": prompt}
            ],
            model="llama-3.1-8b-instant",
            temperature=0.8
        )
        response_text = chat_completion.choices[0].message.content
        match = re.search(r'\{.*\}', response_text, re.DOTALL)
        return json.loads(match.group(0)) if match else {}
    except:
        return {"summary": "The celestial alignment is unstable. Please try again later, dear."}

@app.route("/api/kart-sec", methods=["GET"])
def kart_sec_api():
    all_cards = load_cards()
    selected_cards = random.sample(all_cards, 3)
    return jsonify(selected_cards)

@app.route("/api/yorumla", methods=["POST"])
def yorumla_api():
    data = request.json
    return jsonify(yapay_zekaya_yorumlat(data['cards'][0], data['cards'][1], data['cards'][2], data.get('user', {})))

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)