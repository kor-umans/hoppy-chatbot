import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from anthropic import Anthropic
from dotenv import load_dotenv
from knowledge_base import SYSTEM_PROMPT, HOPPY_FAQ

load_dotenv()

app = Flask(__name__)
CORS(app)

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

FULL_SYSTEM_PROMPT = SYSTEM_PROMPT.replace("{HOPPY_FAQ}", HOPPY_FAQ)


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "Missing message field"}), 400

    user_message = data["message"].strip()
    if not user_message:
        return jsonify({"error": "Message cannot be empty"}), 400

    conversation_history = data.get("conversation_history", [])

    # Validate history shape — drop malformed entries silently
    valid_history = [
        m for m in conversation_history
        if isinstance(m, dict) and m.get("role") in ("user", "assistant") and "content" in m
    ]

    messages = valid_history + [{"role": "user", "content": user_message}]

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=500,
            system=FULL_SYSTEM_PROMPT,
            messages=messages,
        )
        reply = response.content[0].text
        confidence = 0.95 if response.stop_reason == "end_turn" else 0.70
    except Exception as e:
        app.logger.error("Claude API error: %s", e)
        return jsonify({"error": "AI service unavailable, please try again."}), 503

    return jsonify({"reply": reply, "confidence": confidence})


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
