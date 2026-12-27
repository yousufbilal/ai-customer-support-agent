import requests
from dotenv import load_dotenv
import os
import json
load_dotenv()

WHATSAPP_ACCESS_TOKEN = os.getenv('WHATSAPP_ACCESS_TOKEN')

def send_whatsapp_message(user_input):

    # user_input = input("Message: ")

    url = 'https://graph.facebook.com/v25.0/1578618221992802/messages'
    headers = {'Authorization': f'Bearer {WHATSAPP_ACCESS_TOKEN}',
               'Content-Type': 'application/json'}

    data = {
        "messaging_product": 'whatsapp',
        "to": "447494454048",
        "type": "text",
        # "text":{"body":"yousuf you are the greatest person ever"}
        "text":{"body":user_input}}
    
    response = requests.post(url, headers=headers,json=data)

    return response


# response = send_whatsapp_message()
# print(response.status_code)
# print(response.text)



