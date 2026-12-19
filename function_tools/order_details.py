from typing import Optional

def order_details_func(
      bouquet: str,
      size: str,
      price: int,
      delivery_date: str,
      delivery_time: str,
      address: str,
      recipient_name: str,
      recipient_phone: str,
      sender_name: Optional[str] = None,
      sender_phone: Optional[str] = None,
      gift_message: Optional[str] = None,
      custom_request: Optional[str] = None,
   ) -> dict:

   """
    Save details of the customer's order as they share them.

    Call this whenever the customer gives any order detail, even just one,
    such as the bouquet they picked, the delivery date or the recipient's
    name. Only fill in what the customer actually said and leave the rest
    empty. Never guess or make up a detail.

    Do NOT call this for browsing questions like prices or recommendations.
    Do NOT tell the customer the order is confirmed. Hamza confirms every order.

    Args:
        bouquet (str): the bouquet name, e.g. "Blush Garden"
        size (str): one of Mini, Small, Medium, Large
        price (int): the bouquet price in PKR from the price tool, e.g. 8000
        delivery_date (str): the delivery date, e.g. "26 December"
        delivery_time (str): the delivery time, e.g. "4pm"
        address (str): the full delivery address
        recipient_name (str): the name of the person receiving the flowers
        recipient_phone (str): the recipient's phone number, exactly as given, e.g. "03001234567"
        sender_name (str): the name of the customer sending the flowers
        sender_phone (str): the sender's phone number, exactly as given
        gift_message (str, optional): the gift card message, exactly as written,
            up to 200 characters. Leave empty if the customer doesn't want one.
        custom_request (str, optional): any custom request, e.g. different
            flowers or colours. Leave empty if there is none.
   """

   order_details = {
      "bouquet": bouquet,
      "size": size,
      "price": price,
      "delivery_date": delivery_date,
      "delivery_time": delivery_time,
      "address": address,
      "recipient_name": recipient_name,
      "recipient_phone": recipient_phone,
      "sender_name": sender_name,
      "sender_phone": sender_phone,
      "gift_message": gift_message,
      "custom_request": custom_request,
   }

   return order_details


# order_details_func(
#     bouquet="Blush Garden",
#     size="Medium",
#     price=8000,
#     delivery_date="26 December",
#     delivery_time="4pm",
#     address="House 12, Street 5, DHA Phase 6, Karachi",
#     recipient_name="Ayesha",
#     recipient_phone="03001234567",
#     sender_name="Bilal",
#     sender_phone="03009876543",
#     gift_message="Happy birthday Ayesha, love you!",
# )
