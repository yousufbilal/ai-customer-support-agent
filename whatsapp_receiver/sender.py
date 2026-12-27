import requests

data = {
    "name":"yousuf",
    "title":"king"
}

def sender_func():
    response = requests.post('http://127.0.0.1:5000/test',json=data)
    print(response)

sender_func()