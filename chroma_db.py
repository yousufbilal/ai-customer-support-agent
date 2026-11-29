import chromadb
from rag_pdf_tools import chunking

def chroma_db_func():

    num_id = 0
    id_lenght = []

    chunked_data = chunking()

    chroma_client = chromadb.Client()

    collection = chroma_client.get_or_create_collection(name="Aloure_knoweldge_base_collection")

    for x in range(len(chunked_data)):
        num_id = num_id + 1
        collection_ids = f'id{num_id}'
        id_lenght.append(collection_ids)
        string_conversion_chunk = " ".join(chunked_data[x])
        print(string_conversion_chunk)
        print(collection_ids)

        collection.add(
            ids = collection_ids,
            documents= string_conversion_chunk
        )

    
    # print(num_id)

    # collection.add(
    #     ids = ["id1","id2","id3","id4","id5","id6","id7","id8","id9","id10","id11","id12","id13"],
    #     documents= chunked_data
    # )

    # results = collection.query(
    #     query_texts=["This is a query aloure knowledge base"], # Chroma will embed this for you
    #     n_results=2 # how many results to return
    # )

    # print(results)

chroma_db_func()