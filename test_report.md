# Test Report – RAG-Based FAQ Chatbot

## 1. Project Overview

**Project Name:** RAG-Based FAQ Chatbot  
**Dataset:** SMU FAQ Dataset (Hugging Face)  
**Technologies Used:** Python, Streamlit, Sentence Transformers, FAISS, Groq API

The objective of testing is to verify that the chatbot retrieves relevant information from the FAQ dataset and generates accurate, context-based answers.

## 2. Testing Environment

- **Operating System:** Windows
- **Programming Language:** Python
- **Interface:** Streamlit
- **Embedding Model:** all-MiniLM-L6-v2
- **Vector Database:** FAISS
- **LLM:** Groq API

## 3. Test Cases

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Load the FAQ dataset | Dataset loads successfully | Dataset loaded successfully | Pass |
| TC02 | Generate text embeddings | Embeddings are generated without errors | Embeddings generated successfully | Pass |
| TC03 | Create FAISS vector index | Vector index is created successfully | Index created successfully | Pass |
| TC04 | Ask a relevant FAQ question | Chatbot retrieves relevant context and generates an answer | Relevant answer generated | Pass |
| TC05 | Ask an unrelated question | Chatbot displays an appropriate fallback response | Fallback response displayed | Pass |
| TC06 | Submit an empty query | Chatbot handles empty input without crashing | Empty input handled | Pass |
| TC07 | Check Streamlit interface | Chat interface loads and accepts user input | Interface works as expected | Pass |

**Note:** Update the Actual Result and Status columns to reflect the tests you really performed.

## 4. Sample Questions Tested

1. What programs are offered by SMU?
2. What are the admission requirements?
3. How can students contact the university?
4. What is the fee structure?
5. Tell me something unrelated to the FAQ dataset.

## 5. Observations

- The chatbot successfully loads and processes the FAQ dataset.
- FAISS retrieves relevant information based on the user's query.
- The language model generates answers using the retrieved context.
- The chatbot provides a fallback response when relevant information is unavailable.
- The Streamlit interface allows users to interact with the chatbot.

## 6. Conclusion

The RAG-based FAQ chatbot was tested for dataset loading, embedding generation, vector search, question answering, fallback handling, and user interface functionality. The tests indicate that the system performs its intended tasks and provides context-based responses to user queries.

