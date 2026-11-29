import chromadb
from text_cleaning_chunking import chunking

def chroma_db_func():

    num_id = 0
    id_lenght = []

    chunked_data = chunking()

    chroma_client = chromadb.PersistentClient(path="./chroma_store")

    collection = chroma_client.get_or_create_collection(name="Aloure_knoweldge_base_collection")

    for x in range(len(chunked_data)):
        num_id = num_id + 1
        collection_ids = f'id{num_id}'
        id_lenght.append(collection_ids)
        string_conversion_chunk = " ".join(chunked_data[x])
        # print(string_conversion_chunk)
        # print(collection_ids)

        collection.add(
            ids = collection_ids,
            documents= string_conversion_chunk
        )

    return collection

    # results = collection.query(
    #     query_texts=["I want the Pink Rose Garden Box for my mum's birthday tomorrow"], 
    #     n_results=1
    # )

    # print(results)

# chroma_db_func()