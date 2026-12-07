from pypdf import PdfReader
import chromadb

chroma_client = chromadb.Client()

def aloure_pdf_reader():
    reader = PdfReader('data/Aloure_Flowers_Knowledge_Base.pdf')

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
    chunks = []

    headings = [
                "2. About Aloure Flowers",
                "3. How ordering works today",
                "5. Delivery",
                "6.2 Bouquet details",]

    cleaned_text = aloure_pdf_reader()

    split_lines = cleaned_text.splitlines()

    for values in headings:

        index_values = split_lines.index(values)

    chunks.append(split_lines[9:28])
    chunks.append(split_lines[28:37])
    chunks.append(split_lines[51:63])
    
    return chunks

chunking()