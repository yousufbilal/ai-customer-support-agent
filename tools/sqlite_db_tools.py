import sqlite3
from collections import Counter

def get_bouquets_for_occasion(occasion, name = None):
    """
    Suggest bouquets for an occasion.

    Args:
        occasion (str): One of: Birthday, Love, Anniversary, Congratulations,
            For Her, For Mom, I'm Sorry, Just Because.
        name (str, optional): Flower name only, singular, e.g. "rose".

    Examples:
        "flowers for my mum's birthday" -> occasion="Birthday"
        "roses for valentine's" -> occasion="Love", name="rose"
    """

    connection = sqlite3.connect("data/aloure_flowers.db")
    bouquet_occasion = occasion.title()

    if occasion and name:
        response = connection.execute(
            "SELECT * FROM bouquet_occasions "
            "INNER JOIN bouquet_prices ON bouquet_occasions.bouquet_id = bouquet_prices.bouquet_id "
            "WHERE bouquet_occasions.occasion = ? AND bouquet_prices.bouquet_id LIKE ?",
            [bouquet_occasion, f"%{name}%"])
        
        result = response.fetchall()
        connection.close()
        return result

    if bouquet_occasion:
        response = connection.execute("SELECT * FROM bouquet_occasions INNER JOIN bouquet_prices ON bouquet_occasions.bouquet_id=bouquet_prices.bouquet_id WHERE occasion = ?",[bouquet_occasion])
        result = response.fetchall()
        connection.close()
        return result





def get_bouquets_prices(minimum = None, maximum = None,name = None, ):
    """
    Get bouquet prices, including the cheapest or most expensive.

    Args:
        name (str, optional): Flower name only, singular, e.g. "rose".
        minimum (bool, optional): True for the cheapest.
        maximum (bool, optional): True for the most expensive.

    Examples:
        "price of sunflower" -> name="sunflower"
        "cheapest roses" -> name="rose", minimum=True
        "most expensive flower" -> maximum=True
    """

    connection = sqlite3.connect("data/aloure_flowers.db")

    # if minimum == "True" or minimum == "true":

    print(name)

    if minimum and name:
        response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ? ORDER BY price_rs ASC LIMIT 10", [f"%{name}%"])
        result = response.fetchall()
        connection.close()
        return result

    if maximum and name:
        response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ? ORDER BY price_rs ASC LIMIT 10", [f"%{name}%"])
        result = response.fetchall()
        connection.close()
        return result
    
    if minimum:
        response = connection.execute("SELECT * FROM bouquet_prices ORDER BY price_rs ASC LIMIT 10")
        result = response.fetchall()
        connection.close()
        return result

    # if maximum == "True" or maximum == "true":
    if maximum:
        response = connection.execute("SELECT * FROM bouquet_prices ORDER BY price_rs DESC LIMIT 10")
        result = response.fetchall()
        connection.close()
        return result    

    if name:
        response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ?", [f"%{name}%"])
        result = response.fetchall()
        connection.close()
        return result

    else:
        response = connection.execute("SELECT * FROM bouquet_prices")
        result = response.fetchall()
        connection.close()
        return result


# get_bouquets_prices(None, "YES", "classic red rose")


def fuzzy_matching(name):

    connection = sqlite3.connect("data/aloure_flowers.db")

    flowers_list = []
    complete_flower_list = []

    list_conversion = name.split()
    # print(list_conversion)

    for index, x in enumerate(list_conversion):
        response = connection.execute("SELECT DISTINCT bouquet_id FROM bouquet_prices WHERE bouquet_id LIKE ?", [f"%{x}%"])
        result = response.fetchall()
        flowers_list.append(result)

    for  x in flowers_list:
        for  y in x:
            complete_flower_list.append(y[0])

    print(complete_flower_list)


fuzzy_matching("rose")

# get_bouquets_for_occasion("for her")




