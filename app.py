import os
import requests
import google.genai as genai
from flask import Flask, render_template, request

# ---------------------
# Configuration
# ---------------------
app = Flask(__name__)

GEMINI_API_KEY = "AIzaSyDTPJOl53S2QWtRMXgcH0U-FfIGZhggF3c"

client = genai.Client(api_key=GEMINI_API_KEY)

# Store chat history (in-memory for now)
chat_history = []


# ---------------------
# Helper Functions
# ---------------------

def google_search(query):
    """Fetch real-time results from Google Custom Search API"""
    url = f"https://www.googleapis.com/customsearch/v1?q={query}&key={GOOGLE_SEARCH_API_KEY}&cx={GOOGLE_SEARCH_ENGINE_ID}"
    response = requests.get(url)
    data = response.json()
    if "items" in data:
        return "\n".join([item["title"] + " - " + item["link"] for item in data["items"][:3]])
    return "Sorry, I couldn’t find anything."


def generate_response(user_input):
    """Generate response using Gemini and include history"""
    global chat_history

    # Check if it's a real-time query
    if "price of bitcoin" in user_input.lower() or "weather" in user_input.lower() or "news" in user_input.lower():
        real_time_info = google_search(user_input)
        return f"Here’s what I found online:\n{real_time_info}"

    # Build conversation context
    context = "\n".join([f"User: {msg['user']}\nBot: {msg['bot']}" for msg in chat_history[-5:]])
    prompt = f"{context}\nUser: {user_input}\nBot:"

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )
    bot_reply = response.text.strip()

    # Save to history
    chat_history.append({"user": user_input, "bot": bot_reply})

    return bot_reply


# ---------------------
# Routes
# ---------------------
@app.route("/", methods=["GET", "POST"])
def index():
    bot_reply = ""
    if request.method == "POST":
        user_input = request.form["user_input"]
        bot_reply = generate_response(user_input)

    return render_template("index.html", chat_history=chat_history, bot_reply=bot_reply)


if __name__ == "__main__":
    app.run(debug=True)
