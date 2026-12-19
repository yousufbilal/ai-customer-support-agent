import smtplib
import os
from dotenv import load_dotenv
from function_tools import order_details_func

load_dotenv()

email_password = os.getenv("GMAIL_PASSWORD")

# email = input("SENDER EMAIL: ")
# receiver_email = input("RECEIVER EMAIL: ")
# subject = input("SUBJECT: ")
# message = input("MESSAGE: ")

def order_detail_email():

    order_details =order_details_func

    email = "yousufbilal008@gmail.com"
    receiver_email = "yousufbilal008@gmail.com"
    subject = "Test Subject from Python"
    # message = input("MESSAGE: ")

    # text = f'Subject: {subject}\n\n{message}'

    text = f'Subject: {subject}\n\n{order_details}'

    server = smtplib.SMTP("smtp.gmail.com",587)

    server.starttls()
    # server.login(email,"plbhppmjxylllotb")
    server.login(email,email_password)

    server.sendmail(email,receiver_email,text)

    print("Email has been sent to ",receiver_email)


