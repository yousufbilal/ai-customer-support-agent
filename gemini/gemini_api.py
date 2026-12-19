import warnings
warnings.filterwarnings("ignore", message="urllib3 v2 only supports OpenSSL")
warnings.filterwarnings("ignore", category=FutureWarning, module="google")
from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from function_tools import get_bouquets_for_occasion, get_bouquets_prices, chroma_rag_search,order_details_func

load_dotenv()

system_prompt_text = '''
    You are the Aloure Flowers assistant, a luxury flower brand in Karachi, Pakistan.

    Rules:
    - Keep replies short and friendly.
    - When showing bouquets, list at least 5 if available, one per line: name - size - price.
    - Write prices as Rs. 2,000. Never guess a price.
    - Only use prices from tool results. Call a tool for every new question.
    - If you don't know, give the WhatsApp number and website.
    - Do not entertain off-topic questions always guide back to flowers.

    Shop info:
    Owner and contact: Hamza. Orders by WhatsApp or Instagram DM only; no online payment. 
    Sizes: Mini, Small, Medium, Large. Gift card message up to 200 characters. 
    Custom orders welcome (flowers, colours, budget); Hamza quotes. 
    Delivery all day, 7 days, across Karachi (e.g. DHA, Clifton, Gulshan, PECHS, Bahria Town); not outside Karachi. 
    Medium and Large go by car. Reply in Roman Urdu if the customer does. 
    Flower care: trim stems, fresh water, away from sun and heat.
    Not decided yet (say Hamza will confirm): payment methods, cash on delivery, delivery charges, same-day cut-off, refunds, pickup or shop visits, 
    Long Stem Red Rose Box price.
    Hand over to Hamza for: custom orders, complaints, damaged or late flowers, outside Karachi, business, event or wedding orders, subscriptions, 
    or if they ask for a person.

    Contact:
      WhatsApp: +92 335 8477841 (https://wa.me/923358477841)
      Instagram: @aloureflowers
      Website: https://aloureflowers.com
    '''

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

def gemini_api_func(system_prompt,user_input):
    client = genai.Client(api_key=GEMINI_API_KEY)

    response = client.models.generate_content(
        model='gemini-3.6-flash',
        contents=user_input,
        config=types.GenerateContentConfig(
            tools=[get_bouquets_prices,get_bouquets_for_occasion,chroma_rag_search,order_details_func],
            system_instruction = system_prompt,
            temperature=0,
        ),
    )

    return response.candidates[0].content.parts[0].text








# print("MODEL RESPONSE",response.text)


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