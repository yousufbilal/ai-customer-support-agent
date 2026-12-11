import sqlite3
from collections import Counter
import difflib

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

    fuzzy_matching_result = fuzzy_matching(name)

    # print("GET CLOSE MATCH TEST",difflib.get_close_matches("roze", fuzzy_matching_result, n=1))

    final_flower_list = []

    for x in fuzzy_matching_result:

        if minimum and x:
            response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ? ORDER BY price_rs ASC LIMIT 10", [f"%{x}%"])
            result = response.fetchall()
            final_flower_list.append(result)

        elif maximum and x:
            response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ? ORDER BY price_rs DESC LIMIT 10", [f"%{x}%"])
            result = response.fetchall()
            final_flower_list.append(result)
        
        # elif minimum:
        #     response = connection.execute("SELECT * FROM bouquet_prices ORDER BY price_rs ASC LIMIT 10")
        #     result = response.fetchall()
        #     final_flower_list.append(result)

        # elif maximum:
        #     response = connection.execute("SELECT * FROM bouquet_prices ORDER BY price_rs DESC LIMIT 10")
        #     result = response.fetchall()
        #     final_flower_list.append(result)

        elif x:
            response = connection.execute("SELECT * FROM bouquet_prices WHERE bouquet_id LIKE ?", [f"%{x}%"])
            result = response.fetchall()
            final_flower_list.append(result)

        else:
            response = connection.execute("SELECT * FROM bouquet_prices")
            result = response.fetchall()
            final_flower_list.append(result)

    connection.close()
    return final_flower_list


def fuzzy_matching(name):

    connection = sqlite3.connect("data/aloure_flowers.db")

    flowers_list = []
    complete_flower_list = []

    if name:
        list_conversion = name.split()

        for index, x in enumerate(list_conversion):
            response = connection.execute("SELECT DISTINCT bouquet_id FROM bouquet_prices WHERE bouquet_id LIKE ?", [f"%{x}%"])
            result = response.fetchall()
            flowers_list.append(result)

        for  x in flowers_list:
            for  y in x:
                complete_flower_list.append(y[0])

        return complete_flower_list
    
    else:
        response = connection.execute("SELECT * FROM bouquet_prices ORDER BY price_rs ASC LIMIT 15")
        result = response.fetchall()
        flowers_list.append(result)

        for  x in flowers_list:
            for  y in x:
                complete_flower_list.append(y[0])

        return complete_flower_list
    

# get_bouquets_prices("Yes", None, None)
# get_bouquets_prices(None, None, "rose")


# fuzzy_matching("classic red rose")
# get_bouquets_for_occasion("for her")