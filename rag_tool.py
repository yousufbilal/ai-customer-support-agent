from chroma_db import chroma_db_func

def chroma_rag_search(model_query):

    """
    Search the Aloure Flowers knowledge base for the section that best matches a customer question.

    Use this tool whenever a customer asks about Aloure Flowers: bouquets, prices, sizes,
    delivery, ordering, payment, or policies.

    Args:
        model_query (str): The customer's question, or a short search phrase based on it.

    Returns:
        dict: The raw Chroma query results, including the matching document text,
        ids and distances.
    """

    collection = chroma_db_func()

    results = collection.query(
    query_texts=[model_query], 
    n_results=1 )

    return results

