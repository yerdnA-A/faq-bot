import os
from twilio.rest import Client
import json
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

account_sid = os.getenv("SID")
auth_token = os.getenv("TOKEN")
client = Client(account_sid, auth_token)
my_whats = os.getenv("MY_WHATS")

message = client.messages.create(
    from_="whatsapp:+14155238886",
    to=f"whatsapp:{my_whats}",
    content_sid="HXb5b62575e6e4ff6129ad7c8efe1f983e",
    content_variables=json.dumps({"1": "29 September 2025", "2": "11:03am"}),
)

print(message.body)