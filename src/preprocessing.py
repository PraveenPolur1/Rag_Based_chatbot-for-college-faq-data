def create_documents(df):

    documents = []

    for _, row in df.iterrows():

        text = (
            f"Question: {row['question']} "
            f"Answer: {row['answer']}"
        )

        documents.append(text)

    return documents
