from pypdf import PdfReader
import chromadb

chroma_client = chromadb.Client()

def aloure_pdf_reader():
    reader = PdfReader('Aloure_Flowers_Knowledge_Base.pdf')

    full_text = ""
    cleaned_text = ""

    for page in reader.pages:
        full_text = full_text + page.extract_text() + "\n"

    junk = [
        "Aloure Flowers — Chatbot Knowledge Base",
        "Prepared for the chatbot developer · Owner: Hamza · Data as of 19 November 2026",
        "Aloure Flowers — Chatbot Knowledge Base",
        "Page 1 of 9",
        "Page 2 of 9",
        "Page 3 of 9",
        "Page 4 of 9",
        "Page 5 of 9",
        "Page 6 of 9",
        "Page 7 of 9",
        "Page 8 of 9",
        "Page 9 of 9",
        ]

    for x in junk:
        full_text = full_text.replace(x, "")

    return full_text


def chunking():
    headings = ["1. How to use this document",
                "2. About Aloure Flowers",
                "3. How ordering works today",
                "4. Sizes and pricing rules",
                "5. Delivery",
                "6. Catalogue",
                "6.1 Price list (confirmed prices)",
                "6.2 Bouquet details",
                "6.3 Recommending a bouquet",
                "7. Common questions and suggested answers",
                "8. When the bot must hand over to Hamza",
                "9. Sample conversations",
                "10. To confirm before launch",
                "11. Notes for the developer",]

    chunks = []
    cleaned_text = aloure_pdf_reader()

    split_lines = cleaned_text.splitlines()

    for values in headings:
        index_values = split_lines.index(values)
        # print("index value:",index_values," The Value:", values)

    chunks.append(split_lines[2:9])
    chunks.append(split_lines[9:28])
    chunks.append(split_lines[28:39])
    chunks.append(split_lines[39:51])
    chunks.append(split_lines[51:63])
    chunks.append(split_lines[63:93])
    chunks.append(split_lines[93:195])
    chunks.append(split_lines[195:207])
    chunks.append(split_lines[207:239])
    chunks.append(split_lines[239:251])
    chunks.append(split_lines[251:265])
    chunks.append(split_lines[265:276])
    chunks.append(split_lines[276:])

    return chunks

    



# aloure_pdf_reader()


# def vector_db_creation():

#     pdf_data = str(aloure_pdf_reader())

#     print(type(pdf_data))

#     client = chromadb.PersistentClient(path="./alore_knowledge_base")
#     collection = chroma_client.get_or_create_collection(name="alore_knowledge_base_collection")

#     collection.add(
#     documents = [pdf_data],
#     metadatas = [{"source": "aloure info"}],
#     ids = ["id1"])

#     results = collection.query(query_texts=["how do i order?"], n_results=2)

#     print(results)

# vector_db_creation()