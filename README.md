<img width="1375" height="871" alt="Screenshot 2025-09-08 225747" src="https://github.com/user-attachments/assets/76cd2364-80bf-40d3-a1f9-adbc5f6b352c" />

🤖 Gemini Chatbot with Memory + Real-Time Search

A Flask-based chatbot powered by Google Gemini API that can:
💬 Remember recent conversation history
🌐 Answer real-time queries (Bitcoin price, weather, news, etc.) using Google Search API
🎨 Display messages in a simple chat-style UI

##🚀 Features
Context-aware conversation (remembers last 5 messages)
Integration with Google Generative AI API (Gemini)
Real-time info retrieval using Google Custom Search API
Lightweight Flask web app with HTML/CSS chat interface

##🛠️ Installation
1. Clone the repo
git clone https://github.com/ISHAAD09/Gemini-Chatbot.git
cd Gemini-Chatbot

2. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

3. Install dependencies
pip install -r requirements.txt

##🔑 API Keys Setup
Google Gemini API

1.Go to Google AI Studio
2.Create an API key
3.Save it in environment variable:
# Windows PowerShell
setx GEMINI_API_KEY "your_gemini_key_here"

##Google Custom Search API

1.Go to Google Cloud Console
2.Enable Custom Search JSON API
3.Create a Search Engine ID (cx) at Programmable Search Engine
4.Save both in environment variables:

▶️ Run the Chatbot
python app.py


Open browser: 👉 http://127.0.0.1:5000

📂 Project Structure
gemini-chatbot/
│── app.py               # Main Flask app
│── templates/
│   └── index.html       # Chat UI
│── requirements.txt     # Python dependencies
│── README.md            # Project guide

✅ Example Queries

"Tell me a joke" → 🤖 Gemini responds

"What’s the weather in Mumbai?" → 🌦️ Uses Google Search API

"What is the price of Bitcoin today?" → 💹 Real-time info

"Remind me what I said before" → 🧠 Memory support
