from flask import Flask, render_template, request, jsonify, send_file
from chatbot import get_career_response
from voice_output import create_speech
import os

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    history = data.get("history") or []
    language = data.get("language") or "English"

    if not message:
        return jsonify({"error": "Please enter your question."}), 400

    try:
        answer = get_career_response(message, history, language)
        return jsonify({"answer": answer})
    except Exception as exc:
        app.logger.exception("Chat request failed")
        return jsonify({"error": str(exc)}), 500

@app.post("/speak")
def speak():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    language = data.get("language") or "English"
    if not text:
        return jsonify({"error": "No response text to speak."}), 400
    try:
        audio_path = create_speech(text, language)
        return send_file(audio_path, mimetype="audio/mpeg", as_attachment=False)
    except Exception as exc:
        app.logger.exception("Text-to-speech failed")
        return jsonify({"error": str(exc)}), 500

if __name__ == "__main__":
    print("=" * 54)
    print("CAREERPATH AI - Python 3.14 / Ollama")
    print("Open http://127.0.0.1:7860 in your browser")
    print("=" * 54)
    app.run(host="127.0.0.1", port=7860, debug=False)
