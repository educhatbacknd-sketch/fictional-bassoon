from openai import OpenAI
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)
CORS(app)

SYSTEM_PROMPT = """
Você é o EduChat, uma inteligência artificial educacional.
Responda de forma curta, clara e objetiva.
Use linguagem simples para alunos e adultos.
Evite palavras difíceis.
"""

@app.route("/chat", methods=["POST"])
def chat():
    pergunta = request.json["pergunta"]

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": pergunta}
        ],
        max_tokens=120
    )

    return jsonify({
        "resposta": resposta.choices[0].message.content
    })

app.run(host="0.0.0.0", port=10000)
