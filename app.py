import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

account_sid = os.getenv("SID")
auth_token = os.getenv("TOKEN")


client = Client(account_sid, auth_token)

message = client.messages.create(
    body="Teste ENV",
    from_='whatsapp:+14155238886',
    to='whatsapp:+5519993241774'
)

print("Mensagem enviada, SID:", message.sid)
