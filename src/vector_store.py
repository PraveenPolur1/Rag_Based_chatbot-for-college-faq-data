import faiss
import numpy as np

def create_vector_store(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(
        np.asarray(embeddings, dtype="float32")
    )
    
    return index
