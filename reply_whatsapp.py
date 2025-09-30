import os
from twilio.rest import Client
import json
from twilio.rest import Client
from dotenv import load_dotenv

from flask import Flask, request, Response # <-------- Para obter a resposta
from twilio.twiml.messaging_response import MessagingResponse # <-------- Para obter a resposta


load_dotenv()

account_sid = os.getenv("SID")
auth_token = os.getenv("TOKEN")
client = Client(account_sid, auth_token)
my_whats = os.getenv("MY_WHATS")


app = Flask(__name__)

@app.route("/reply_whatsapp", methods=['POST'])
def reply_whatsapp():
	# Create a new Twilio MessagingResponse
	resp = MessagingResponse()
	resp.message("Message received! Hello again from the Twilio Sandbox for WhatsApp.")

	# Return the TwiML (as XML) response
	return Response(str(resp), mimetype='text/xml')

if __name__ == "__main__":
	app.run(port=3000)