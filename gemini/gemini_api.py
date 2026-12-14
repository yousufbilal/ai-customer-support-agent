import requests
from dotenv import load_dotenv
import os

load_dotenv()

def gemini_battle_background():

    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent"

    headers = {
        "x-goog-api-key": GEMINI_API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "contents": [
            {
                "parts": [
                    {"text": f'''hello how are you'''}]
            }
        ]
    }

    response = requests.post(url,headers=headers,json=body)

    data = response.json()
    llm_response = data["candidates"][0]["content"]["parts"][0]["text"]

    print(llm_response)

    # return llm_response

gemini_battle_background()