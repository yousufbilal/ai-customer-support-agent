from flask import Flask,request

app = Flask(__name__)

VERIFY_TOKEN = "my_secret_word"  

@app.route("/webhook", methods=["GET"])
def verify_webhook():
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if token == VERIFY_TOKEN:
        return challenge

    return "Wrong token", 403


@app.route("/webhook",methods=['GET', 'POST'])
def hello_world():
    variable = request.get_json()
    print(variable["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"])

    return "<p>OK</p>"

