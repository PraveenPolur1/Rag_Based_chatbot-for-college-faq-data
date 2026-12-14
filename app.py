import streamlit as st
from src.chatbot import chatbot

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓"
)

st.title("🎓 College FAQ Chatbot")

st.write(
    "Ask questions about college information."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask your question...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching dataset..."):
            answer = chatbot(question)

        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()