import requests

data = {
    "name":"yousuf",
    "title":"king"
}

def sender_func():

    while True:
        user_input = input()
        r = requests.post('http://127.0.0.1:5000/webhook',json=user_input)

        if user_input == "quit":
            break

sender_func()
