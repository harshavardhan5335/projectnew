
from flask import Flask, request, jsonify
from emotion_detector import detect_emotion
from camera_emotion import detect_face_emotion
import subprocess


app = Flask(__name__, static_folder="static", static_url_path="")

@app.route("/")
def home():
    return app.send_static_file("index.html")

SYSTEM_PROMPT = """
You are an emotion-only AI chatbot.
You must ONLY talk about emotions and feelings.
Do not give advice or technical explanations.
"""

REDIRECT_MSG = "I’m here only to talk about emotions. How are you feeling?"

def ask_llm(prompt):
    result = subprocess.run(
        ["ollama", "run", "mistral", prompt],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

@app.route("/chat", methods=["POST"])
def chat():

    text = request.json["message"]

    emotion, score = detect_emotion(text)

    if score < 0.4:
        return jsonify({"reply": REDIRECT_MSG})

    prompt = SYSTEM_PROMPT + "\nUser:" + text + "\nAssistant:"
    reply = ask_llm(prompt)

    return jsonify({"reply": reply})

@app.route("/camera_emotion")
def camera_emotion():

    emotion = detect_face_emotion()

    if emotion is None:
        return jsonify({
            "emotion": "unknown",
            "reply": "I couldn't detect your face."
        })

    prompt = f"""
The user's facial emotion is {emotion}.
Respond with emotional support in a calm and caring way.
"""

    reply = ask_llm(prompt)

    return jsonify({
        "emotion": emotion,
        "reply": reply
    })

if __name__ == "__main__":
    app.run(debug=True)

