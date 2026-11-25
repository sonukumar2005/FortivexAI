
from rag.vector_store import collection

def retrieve_context(query: str):

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    documents = results.get("documents", [[]])[0]

    return "\n".join(documents)
