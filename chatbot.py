from ollama import ChatResponse, chat
from function_tools import get_bouquets_for_occasion, get_bouquets_prices, chroma_rag_search,send_whatsapp_message
from whatsapp_receiver import receive_user_text

def cahtbot_func():

    message_list = []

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

    print("How may i help you 🌸 \nenter quit to end \n")

    while True:

        user_input = input("USER TEXT:")

        messages = {'role': 'user', 'content': user_input}
        system_prompt = {'role': 'system', 'content': system_prompt_text}

        message_list.append(messages)
        message_list.append(system_prompt)
        
        if user_input == "quit":
            break

        available_functions = {
            'get_bouquets_for_occasion': get_bouquets_for_occasion,
            'get_bouquets_prices': get_bouquets_prices,
            'chroma_rag_search': chroma_rag_search,
        }

        response: ChatResponse = chat(
            'qwen2.5:3b',
            # "qwen3:4b",
            messages=message_list,
            tools=[get_bouquets_for_occasion, get_bouquets_prices, chroma_rag_search],
        )

        if response.message.tool_calls:
            message_list.append(response.message)

            for tool in response.message.tool_calls:
                function_to_call = available_functions.get(tool.function.name)

                if function_to_call:
                    print('Calling function:', tool.function.name)
                    print('Arguments:', tool.function.arguments)
                    output = function_to_call(**tool.function.arguments)
                else:
                    print('Function', tool.function.name, 'not found')
                    output = 'Function not found'

                message_list.append({'role': 'tool', 'content': str(output), 'tool_name': tool.function.name})

            final_response = chat('qwen2.5:3b', messages=message_list)
            message_list.append({'role': 'assistant ', 'content': final_response.message.content})
            print('**TOOL RESPONSE**', final_response.message.content)
            whatsapp_response = send_whatsapp_message()

        else:
            # print('****No tool calls returned from model***')
            print("**NO TOOL RESPONSE**",response.message.content)
            whatsapp_response = send_whatsapp_message(response.message.content)


cahtbot_func()