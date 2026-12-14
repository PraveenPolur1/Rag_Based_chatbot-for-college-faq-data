import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

FALLBACK = (
    "I could not find this information "
    "in the provided dataset."
)

def generate_answer(question, context):

    prompt = f"""
    You are a dataset-based FAQ chatbot.

    Rules:
    1. Answer ONLY using the context below.
    2. Never use your general knowledge.
    3. Never invent or assume information.
    4. If the context does not contain the answer,
       return exactly:
       {FALLBACK}

    Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Follow the dataset-only answering rules."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
