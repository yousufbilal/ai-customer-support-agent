from chroma_db import chroma_db_func

def chroma_rag_search(model_query):
    """
    Search the Aloure Flowers policy and information guide.

    Call this for questions about how Aloure works: how to order, delivery areas
    and timing, payment, gift messages, customised orders, refunds or damaged
    flowers, subscriptions, corporate or wedding orders, flower care, pickup,
    and contact details.
    Do NOT call this for the price of a bouquet or for gift recommendations.
    Use the price tool or the find bouquets tool for those.

    Args:
        model_query (str): A short search phrase based on the customer's question.
            Example: "can I pay cash on delivery" becomes "payment methods".

    Returns:
        str: The matching section of the guide. If it says something is TBC,
        do not guess. Hand the customer over to Hamza.
    """

    collection = chroma_db_func()

    results = collection.query(
    query_texts=[model_query], 
    n_results=1 )

    return results

