from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from respostas import faqs

app = Flask(__name__)

# Carregar perguntas e respostas

@app.route("/bot", methods=["POST"])
def bot():
    incoming_msg = request.values.get("Body", "").strip().lower()
    response = MessagingResponse()
    msg = response.message()

    if incoming_msg in faqs:
        msg.body(faqs[incoming_msg])
    else:
        msg.body("Desculpe, não entendi 🤔. Tente perguntar de outra forma ou envie 'oi' para ver as opções.")
    
    return str(response)

@app.route("/")
def home():
    return "FAQ Bot ativo ✅"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
