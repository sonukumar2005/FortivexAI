
from rag.vector_store import collection

def ingest_documents():

    with open(
        "knowledge_base/company_info.txt",
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    # Simple chunking
    chunks = [
        text[i:i+500]
        for i in range(0, len(text), 400)
    ]

    for index, chunk in enumerate(chunks):

        collection.upsert(
            ids=[f"company_{index}"],
            documents=[chunk],
            metadatas=[{"source": "company_info.txt"}]
        )

    print(f"Successfully indexed {len(chunks)} chunks")

if __name__ == "__main__":
    ingest_documents()