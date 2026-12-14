# Rag_Based_chatbot-for-college-faq-data

# RAG-Based FAQ Chatbot Using Large Language Models

## Project Overview

This project implements a Retrieval-Augmented Generation (RAG) based chatbot that answers user questions using information from the **Saint Mary's University (SMU) FAQ Dataset**.

The chatbot retrieves relevant information from the dataset using semantic search and generates context-aware responses using a Large Language Model (LLM). It is designed to provide accurate, dataset-grounded answers and avoid generating unsupported information.

## Objectives

- Load and preprocess FAQ data from a CSV dataset.
- Convert FAQ records into text documents.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve relevant documents using FAISS.
- Generate answers using an LLM with retrieved context.
- Build an interactive chatbot interface using Streamlit.
- Prevent unsupported answers through a fallback response.

## Technologies Used

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Embedding Model:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Vector Database:** FAISS
- **LLM:** Groq API
- **Framework:** Streamlit
- **Environment Management:** Python dotenv

## Dataset

**Dataset:** SMU FAQ Dataset

**Source:** [Hugging Face – SMU FAQ Dataset](https://huggingface.co/datasets/tootooba/SMU_FAQDataset)

The dataset contains frequently asked questions and answers related to Saint Mary's University, including admissions, scholarships, academic policies, and student services.

The FAQ records are cleaned and transformed into documents for embedding and semantic retrieval.

## System Architecture

1. **Data Loading:** Load the FAQ dataset using Pandas.
2. **Preprocessing:** Remove duplicate and incomplete records and prepare FAQ documents.
3. **Text Embedding:** Convert documents into numerical vectors using Sentence Transformers.
4. **Vector Storage:** Store embeddings in a FAISS index.
5. **Retrieval:** Convert the user's query into an embedding and retrieve the most relevant FAQ documents.
6. **Response Generation:** Pass the retrieved context to the LLM to generate an answer.
7. **Fallback Handling:** If relevant information is not available in the dataset, return:

   `I could not find this information in the provided dataset.`

8. **User Interface:** Display the chatbot through a Streamlit application.

## Project Structure

```text
rag-dataset-chatbot/
│
├── data/
│   └── college_faq.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   └── chatbot.py
│
├── screenshots/
│   ├── chatbot_home.png
│   ├── chatbot_response.png
│   └── fallback_response.png
│
├── app.py
├── requirements.txt
├── README.md
├── test_report.md
├── .env
└── .gitignore
```

*Note: Adjust the folder and file names above to match your actual project.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd rag-dataset-chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never upload your `.env` file or API key to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to interact with the chatbot.

## Screenshots

### Chatbot Interface

![Chatbot Interface](screenshots/chatbot_home.png)

### Generated Response

![Chatbot Response](screenshots/chatbot_response.png)

### Unsupported Question Handling

![Fallback Response](screenshots/fallback_response.png)

## Testing

The chatbot was tested using different categories of questions:

- Direct factual questions from the FAQ dataset.
- Paraphrased questions.
- Questions related to university services and admissions.
- Questions outside the dataset.
- Unsupported queries to verify fallback handling.

The test results are documented in `test_report.md`.

## Key Features

- Semantic search instead of simple keyword matching.
- Context-based answer generation.
- Retrieval using FAISS vector similarity.
- Sentence Transformer embeddings.
- LLM integration through Groq.
- Dataset-grounded responses.
- Fallback handling for unsupported questions.
- Interactive Streamlit interface.

## Future Enhancements

- Support for multiple CSV and PDF datasets.
- Conversation history and memory.
- Improved retrieval using reranking.
- Evaluation using retrieval and answer-quality metrics.
- Deployment on Streamlit Community Cloud.

## Author

**Praveen Poluri**

AI/ML and Data Science Enthusiast


---

*This project was developed as part of a hands-on implementation of Retrieval-Augmented Generation (RAG) using Python, vector search, embeddings, and Large Language Models.*
