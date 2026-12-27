from flask import Flask,request

app = Flask(__name__)

VERIFY_TOKEN = "my_secret_word"  

@app.route("/test", methods=["GET"])
def verify_webhook():
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if token == VERIFY_TOKEN:
        return challenge

    return "Wrong token", 403


@app.route("/test",methods=["GET","POST"])
def receive_user_text():

    variable = request.get_json()
    response = variable["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]
    print("USER TEST:",response)

    return response

    # return "<p>OK</p>"