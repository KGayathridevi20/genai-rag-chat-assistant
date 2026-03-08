from flask import Flask, request, jsonify
from rag_pipeline import build_vector_store, retrieve_context
from prompt_builder import build_prompt
from openai import OpenAI
import os

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

sessions = {}

build_vector_store()


def generate_answer(prompt):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.json

    session_id = data.get("sessionId")
    message = data.get("message")

    if not message:
        return jsonify({"error": "Message required"}), 400

    history = sessions.get(session_id, [])

    context = retrieve_context(message)

    if len(context) == 0:

        return jsonify({
            "reply": "I don't have enough information to answer that.",
            "tokensUsed": 0,
            "retrievedChunks": 0
        })

    prompt = build_prompt(message, context, history)

    answer = generate_answer(prompt)

    history.append(f"User: {message}")
    history.append(f"Assistant: {answer}")

    sessions[session_id] = history[-10:]

    return jsonify({
        "reply": answer,
        "retrievedChunks": len(context),
        "tokensUsed": 0
    })


if __name__ == "__main__":
    app.run(port=5000)