from rag.chroma_db import chroma_db_func

def chroma_rag_search(model_query:str) ->str:
    """
    Search the Aloure Flowers information guide.

    Call this for questions about how ordering works, delivery areas and
    timing, what is inside a bouquet or what flowers a bouquet uses, and
    general questions about Aloure.
    Do NOT call this for bouquet prices or gift recommendations.
    Use the price tool or the find bouquets tool for those.

    Args:
        model_query (str): A short search phrase based on the customer's
            question. Example: "do you deliver to Lahore" becomes
            "delivery areas".

    Returns:
        str: The matching text from the guide.
    """

    collection = chroma_db_func()

    results = collection.query(
    query_texts=[model_query], 
    n_results=1 )

    # print(results)

    return results


# chroma_rag_search("how to order")

