
import chromadb
from chromadb.utils import embedding_functions

# Persistent database
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Load embedding model
embedding_function = (
    embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
)

# Create or retrieve collection
collection = client.get_or_create_collection(
    name="company_knowledge",
    embedding_function=embedding_function
)