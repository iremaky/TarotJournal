# 🔮 Mystic Tarot - AI Powered Fortune Teller

**Mystic Tarot** is a modern, web-based fortune-telling application that harmonizes traditional Tarot reading with the advanced capabilities of Artificial Intelligence. Developed using **Python (Flask)**, this project simulates a real-world tarot session, providing users with instant, personalized, and mystical interpretations using the ultra-fast **Groq API**.

## 🚀 Features

* **⚡ Ultra-Fast AI Readings:** Powered by **Groq Cloud API (Llama 3 Model)** to analyze card combinations instantly based on the user's specific query and profile.
* **Interactive UI/UX:** Features a gamified user interface with a floating crystal ball, twinkling stars background, and realistic card-flipping animations.
* **Personalized Experience:** Tailors the fortune-telling session based on the user's Name, Birth Date, and Gender.
* **Real-Time Typing Effect:** Simulates a live conversation with a mystic reader using dynamic text rendering.
* **Responsive Design:** Fully optimized for seamless performance on both desktop and mobile devices.

## 🛠 Tech Stack

This project was built using the following technologies:

* **Backend Framework:** Python (Flask) 🐍 *(Core application logic)*
* **Artificial Intelligence:** Groq API (Llama 3.1-8b) 🤖 *(High-performance LLM)*
* **Frontend:** HTML5, CSS3, JavaScript (Fetch API) 🎨 *(User Interface & Animations)*
* **Data Storage:** JSON *(Lightweight storage for Tarot card data)*
* **Deployment:** Render / Vercel ☁️

## 📂 Project Structure

```text
MYSTIC-TAROT/
│
├── app.py                 # Main Flask application and Groq AI integration
├── requirements.txt       # List of Python dependencies
├── tarot_data.json        # Database containing 78 Tarot cards & meanings
├── templates/
│   └── index.html         # Frontend interface (HTML/JS/CSS)
├── Procfile               # Configuration for deployment (Render)
└── .gitignore             # Git ignore rules
📦 Installation & Usage (Local)
Follow these steps to run the project on your local machine:

1. Clone the Repository

Bash

git clone [https://github.com/iremaky/TarotJournal.git](https://github.com/iremaky/TarotJournal.git)
cd TarotJournal
2. Install Dependencies Ensure you have Python installed, then run:

Bash

pip install -r requirements.txt
3. Run the Application Start the local Flask server:

Bash

python app.py
4. Access the App Open your web browser and navigate to: http://127.0.0.1:5000

🔮 How to Use
Enter Your Details: Type your name and select your birth date inside the Crystal Ball on the home screen.

Consult the Orb: Click the "Consult" button to reveal the deck.

Pick Your Cards: Select exactly 3 cards from the deck (representing Past, Present, and Future).

Receive Your Reading: Watch as the AI interprets your cards and reveals your destiny in real-time!

👥 Authors
This project was designed and developed by:

İrem Akay - 230204059

Diclenaz Ermen - 230204020
