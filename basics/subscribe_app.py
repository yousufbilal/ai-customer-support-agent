import os
import requests
from dotenv import load_dotenv

load_dotenv()
WHATSAPP_ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")
WABA_ID = "3920816961406461"   


def subscribe_app_to_whatsapp(waba_id=WABA_ID):

    url = f"https://graph.facebook.com/v25.0/{waba_id}/subscribed_apps"

    headers = {"Authorization": f"Bearer {WHATSAPP_ACCESS_TOKEN}"}

    # print("BEFORE:", requests.get(url, headers=headers).json())

    response = requests.post(url, headers=headers)
    # print("SUBSCRIBE:", response.json())

    # print("AFTER:", requests.get(url, headers=headers).json())

    return response.json()


if __name__ == "__main__":
    subscribe_app_to_whatsapp()