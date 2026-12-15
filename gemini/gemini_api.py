import requests
from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(api_key='GEMINI_API_KEY')

# if not api_key:
#     raise ValueError("No API key found. Please check your .env file.")

response = client.models.generate_content(
    model='Gemini 3.6 Flash' , contents= 'what is the strongest digimon'
)

print(response.text)


# def ai_chatbot_api_func(message_list,available_functions):

#     GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

#     url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent"

#     headers = {
#         "x-goog-api-key": GEMINI_API_KEY,
#         "Content-Type": "application/json"
#     }

#     body = {
        
#         "tools": [{
#             "type": "function",
#             "name": "get_bouquets_for_occasion",
#             "description": "Suggest bouquets for an occasion birthday.",
#             "parameters":{
#                 "type": "function",
#                 "name": "get_bouquets_for_occasion",
#                 "properties": {
#                     "occasion": {"type": "string"},
#                     "name": {"type": "string"},
#                 },
#                 "required": ["occasion"]
#             }
#         }],

#         "contents": [
#             {
#                 "parts": [
#                     {"text": f'''You are the Aloure Flowers assistant, a luxury flower brand in Karachi, Pakistan. 
#                     Keep replies short, warm, and helpful.  Help customers browse bouquets, check prices, or connect with Hamza on 
#                     WhatsApp (+92 335 8477841) or Instagram (@aloureflowers) to place an order.
#                     use this infomration {message_list} and here are the functions {available_functions}'''}]
#             }
#         ]
#     }

#     response = requests.post(url,headers=headers,json=body)

#     data = response.json()
#     llm_response = data["candidates"][0]["content"]["parts"][0]["text"]

#     print(llm_response)

#     return llm_response

# ai_chatbot_api_func("testing","testing function")