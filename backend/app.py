from flask import Flask, request, jsonify
from rag_model import chatbot_response
from db import get_db
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "Message is required"}), 400

    user_msg = data["message"]
    bot_reply = chatbot_response(user_msg)

    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO chats (user_message, bot_reply) VALUES (%s, %s)",
        (user_msg, bot_reply)
    )
    db.commit()
    cursor.close()
    db.close()

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
