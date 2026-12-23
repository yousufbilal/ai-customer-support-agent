import requests
from dotenv import load_dotenv
import os
load_dotenv()


WHATSAPP_ACCESS_TOKEN = os.getenv('WHATSAPP_ACCESS_TOKEN')

def send_whatsapp_message():

    url = 'https://graph.facebook.com/v25.0/1578618221992802/messages'
    headers = {'Authorization': f'Bearer {WHATSAPP_ACCESS_TOKEN}',
               'Content-Type': 'application/json'}

    body = {
        "messaging_product": 'whatsapp',
        "to": "447494454048",
        "type": "text",
        "text":{"body":"yousuf you are the greatest person ever"}
    }
    
    response = requests.post(url, headers=headers,json=body)
    print(response.status_code)
    print(response.text)

# send_whatsapp_message()


def receive_whatsapp_message():

    url = 'https://graph.facebook.com/v25.0/1578618221992802/messages'
    headers = {'Authorization': f'Bearer {WHATSAPP_ACCESS_TOKEN}',
               'Content-Type': 'application/json'}

    # body = {
    #     "messaging_product": 'whatsapp',
    #     "to": "447494454048",
    #     "type": "text",
    #     "text":{"body":"yousuf you are the greatest person ever"}
    # }
    
    response = requests.get(url, headers=headers)
    # print(response.status_code)
    print(response.text)

receive_whatsapp_message()