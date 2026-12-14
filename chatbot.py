
from pathlib import Path

from src.data_loader import load_dataset
from src.preprocessing import create_documents
from src.embeddings import model, generate_embeddings
from src.vector_store import create_vector_store
from src.retriever import retrieve_documents
from src.llm import generate_answer, FALLBACK

# Similarity threshold (tune after testing)
SIMILARITY_THRESHOLD = 0.30

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "faq_data_cleaned.csv"


# Load and prepare dataset
df = load_dataset(DATA_PATH)

# Convert records into documents
documents = create_documents(df)

# Generate embeddings once
embeddings = generate_embeddings(documents)

# Create FAISS index once
index = create_vector_store(embeddings)


def chatbot(question):

    # Retrieve relevant documents
    results = retrieve_documents(
        question,
        model,
        index,
        documents,
        top_k=3
    )

    # Check retrieval results
    relevant = [
        item for item in results
        if item["score"] >= SIMILARITY_THRESHOLD
    ]

    # Return fallback if no relevant information exists
    if not relevant:
        return FALLBACK

    # Prepare context
    context = "\n".join(
        item["document"] for item in relevant
    )

    # Generate grounded answer
    answer = generate_answer(
        question,
        context
    )

    return answer
