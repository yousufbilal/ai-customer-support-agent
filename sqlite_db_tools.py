import sqlite3

def get_bouquets_for_occasion(occasion):
    """
    Find Aloure bouquets by occasion, budget, or price order.
    All prices are in PKR (Pakistani rupees).

    Call this when the customer wants gift ideas or recommendations: for an
    occasion, event or person, for a budget, or for the cheapest or most
    expensive bouquets. Do NOT call it when the customer asks the price of
    one named bouquet. Use the price tool for that.

    Args:
        occasion (str, optional): One of: Birthday, Love, Anniversary,
            Congratulations, For Her, For Mom, I'm Sorry, Just Because.
            If the customer names an event (birthday, anniversary, sorry,
            congratulations), choose that event, even if a person is also
            mentioned. Example: "girlfriend's birthday" means Birthday.
            Use For Her or For Mom only when a person is named and no event.
            Valentine's Day means Love. Leave empty if no occasion was given.
        max_budget (int, optional): The most the customer wants to spend, as
            a number in PKR. Example: "under 5000 rupees" means 5000.
            Leave empty if no budget was given.
        sort (str, optional): "cheapest" for lowest price first, or
            "expensive" for highest price first. Leave empty to use cheapest.

    Returns:
        list: A short list of bouquets, one row each, with the name and the
        lowest price. An empty list means nothing matched.
    """
    
    bouquet_occasion = occasion.title()
    connection = sqlite3.connect("aloure_flowers.db")
    response = connection.execute("SELECT * FROM bouquet_occasions INNER JOIN bouquet_prices ON bouquet_occasions.bouquet_id=bouquet_prices.bouquet_id WHERE occasion = ?",[bouquet_occasion])

    result = response.fetchall()
    print()
    # print("RESULT",result, end="\n")
    print()
    connection.close()
    return result


def get_bouquets_prices(bouquet_id = None):
    """
    Get the prices and sizes of one specific Aloure bouquet.
    All prices are in PKR (Pakistani rupees).

    Call this when the customer asks how much a named bouquet costs, or
    which sizes it comes in. Examples: "how much is the red rose bouquet",
    "does the pink rose garden box come in other sizes", "I want the
    pink rose garden box".
    Do NOT call this for gift ideas, occasions, budgets, or general
    questions like "what is cheapest". Use the find bouquets tool for those.
    If the customer has not named a bouquet, do not call this tool. Ask
    which bouquet they mean.

    Args:
        bouquet_id (str): The bouquet name the customer mentioned, in
            lowercase and singular, key words only.
            Examples: "roses" becomes "rose", "Red Rose Bouquet" becomes
            "red rose", "Pink Rose Garden Box" becomes "pink rose garden box".

    Returns:
        list: Size and price rows for each matching bouquet. An empty list
        means nothing matched. A missing or unconfirmed price means Hamza
        must confirm it, so never guess a price.
    """

    connection = sqlite3.connect("aloure_flowers.db")

    if bouquet_id:
        response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ?", [f"%{bouquet_id}%"])
    else:
        response = connection.execute("SELECT * FROM bouquet_prices")

    result = response.fetchall()
    print()
    # print("RESULT",result, end="\n")
    print()
    connection.close()
    return result

# get_bouquets_prices("sunflower")

# get_bouquets_for_occasion("for her")




