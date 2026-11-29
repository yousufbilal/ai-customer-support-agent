from ollama import ChatResponse, chat
from sqlite_db_tools import get_bouquets_for_occasion , get_bouquets_prices
from rag_tool import chroma_rag_search

message_list = []

while True:

  user_input = input("enter: This is Aloure AI chatbot how may i helo you today \nenter quit to end chat\n")
  messages = {'role': 'user', 'content': user_input}
  message_list.append(messages)
  # print("MESSAGES_1: ",message_list)
  # print('Prompt:', message_list[0]['content'])

  if user_input == "quit":
    break

  available_functions = {'get_bouquets_for_occasion': get_bouquets_for_occasion , "get_bouquets_prices":get_bouquets_prices , "chroma_rag_search":chroma_rag_search}

  response: ChatResponse = chat('qwen2.5:3b', messages=message_list, tools=[get_bouquets_for_occasion,get_bouquets_prices,chroma_rag_search])

  if response.message.tool_calls:
    message_list.append(response.message)
    # print("MESSAGES_2: ",message_list)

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
      # print("MESSAGES_3: ",messages)

      final_response = chat('qwen2.5:3b', messages=message_list)
      message_list.append({'role': 'assistant ', 'content': final_response.message.content})
      print('Final response:', final_response.message.content)

  # else:
  #   print('No tool calls returned from model')
  #   break