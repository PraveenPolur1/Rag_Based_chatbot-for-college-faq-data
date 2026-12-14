def retrieve_documents(
    query, model, index, documents, top_k=3
):

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    scores, indices = index.search(
        query_embedding.astype("float32"),
        top_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1:
            results.append({
                "document": documents[idx],
                "score": float(score)
            })

    return results
