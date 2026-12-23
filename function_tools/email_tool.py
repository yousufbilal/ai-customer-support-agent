import smtplib
import os
from dotenv import load_dotenv
from tabulate import tabulate


load_dotenv()

email_password = os.getenv("GMAIL_PASSWORD")

# email = input("SENDER EMAIL: ")
# receiver_email = input("RECEIVER EMAIL: ")
# subject = input("SUBJECT: ")
# message = input("MESSAGE: ")

def send_email(order_details:str)->str:
    """
    Email a new order request to the shop owner.

    Builds a plain-text email from the customer's confirmed order details
    and sends it from the bot's Gmail account, using the app password
    stored in the .env file.

    Args:
        order_details (dict): The confirmed order, as returned by the
            order details tool.

    Returns:
        None. Prints a confirmation once the email has been sent.
    """

    email = "yousufbilal008@gmail.com"
    receiver_email = "yousufbilal008@gmail.com"
    subject = "Test Subject from Python"
    # message = input("MESSAGE: ")

    pretty_order_detail = tabulate(order_details.items(),headers=["Field", "Value"],colalign=("left", "right"))

    text = f'Subject: {subject}\nContent-Type: text/plain; charset=utf-8\n\n{pretty_order_detail}'

    server = smtplib.SMTP("smtp.gmail.com",587)

    server.starttls()
    server.login(email,email_password)

    server.sendmail(email,receiver_email,text.encode("utf-8"))

    print("Email has been sent to ",receiver_email)


# send_email({
#     "bouquet": "Pink Rose Cloud",
#     "size": "Large",
#     "price": 22000,
#     "delivery_date": "31 December",
#     "delivery_time": "8pm",
#     "address": "Flat 4B, Sea View Apartments, Clifton Block 2, Karachi",
#     "recipient_name": "Sana",
#     "recipient_phone": "03211234567",
#     "sender_name": "Usman",
#     "sender_phone": "03331234567",
#     "gift_message": "Happy anniversary Sana, here's to many more!",
#     "custom_request": "Add a few white roses",
# })


# TEST NUMBER WHATSAPP +1 (555) 645-1438
