from ollama import ChatResponse, chat
from tools import get_bouquets_for_occasion, get_bouquets_prices, chroma_rag_search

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

    Contact:
      WhatsApp: +92 335 8477841 (https://wa.me/923358477841)
      Instagram: @aloureflowers
      Website: https://aloureflowers.com
    '''

    print("How may i help you 🌸 \nenter quit to end \n")

    while True:

        user_input = input("text:")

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
            print('Final response:', final_response.message.content)

        else:
            # print('****No tool calls returned from model***')
            print(response.message.content)

cahtbot_func()