import streamlit as st
import tempfile
from config import setup
from langchain_community.document_loaders import PyPDFLoader

from doc_chat_module import create_vector_db, chat_with_pdf
from normal_chatbot import normal_chat

setup()

st.title("📄VAANI AI: Multilingual GenAI Assistant")

languages = [
    "English",
    "Hindi",
    "Tamil",
    "Telugu",
    "Kannada",
    "Malayalam",
    "Bengali",
    "Marathi"
]

mode = st.radio("Select Mode", ["Chat with PDF", "Normal Chatbot"])

# =========================
# 📄 CHAT WITH PDF
# =========================
if mode == "Chat with PDF":

    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            path = tmp.name

        loader = PyPDFLoader(path)
        docs = loader.load()

        create_vector_db(docs)
        st.success("✅ PDF processed!")

    query = st.text_input("Ask question")

    lang = st.selectbox("Answer Language", languages)

    if st.button("Ask PDF"):
        answer = chat_with_pdf(query, lang)
        st.success(answer)


# =========================
# 🤖 NORMAL CHATBOT
# =========================
else:

    query = st.text_input("Ask anything")
    lang = st.selectbox("Language", languages)

    if st.button("Ask Bot"):
        response = normal_chat(query, lang)
        st.success(response)