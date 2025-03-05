import requests
import json
import uuid
from datetime import datetime

with open("config.json", "r") as file:
    config = json.load(file)

CLIENT_ID = config["CLIENT_ID"]
CLIENT_SECRET = config["CLIENT_SECRET"]

def get_access_token():
    url = "https://api-m.sandbox.paypal.com/v1/oauth2/token"
    headers = {"Accept": "application/json", "Accept-Language": "en_US"}
    data = {"grant_type": "client_credentials"}

    response = requests.post(url, headers=headers, data=data, auth=(CLIENT_ID, CLIENT_SECRET))
    response.raise_for_status()
    return response.json()["access_token"]

def create_test_transaction(access_token, amount, receiver, currency="USD"):
    url = "https://api-m.sandbox.paypal.com/v1/payments/payouts"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}"
    }
    batch_id = f"batch_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
    payload = {
        "sender_batch_header": {
            "email_subject": "Test Payout",
            "sender_batch_id": batch_id
        },
        "items": [
            {
                "recipient_type": "EMAIL",
                "amount": {"value": f"{amount}", "currency": currency},
                "receiver": receiver,
                "note": "Test transaction for analytics",
                "sender_item_id": f"item_{uuid.uuid4().hex[:6]}"
            }
        ]
    }
    response = requests.post(url, headers=headers, data=json.dumps(payload))
    if response.status_code == 201:
        print(f"✅ Transaction Created: {response.json()}")
    else:
        print(f"❌ Failed to Create Transaction: {response.status_code}, {response.text}")

def main():
    token = get_access_token()
    print(f"✅ Got Access Token: {token}")

    receivers = ["sb-epvee38171217@business.example.com"]  # You can load from file if needed

    for i, receiver in enumerate(receivers):
        create_test_transaction(token, amount=round(10 + i * 5, 2), receiver=receiver)

if __name__ == "__main__":
    main()
