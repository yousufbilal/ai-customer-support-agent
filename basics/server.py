from flask import Flask,request

app = Flask(__name__)

@app.route("/webhook",methods=['GET', 'POST'])
def hello_world():
    variable = request.get_json()
    # print(variable["name"],variable["title"])
    print(variable)

    return "<p>OK</p>"

