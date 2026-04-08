import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain

FAISS_PATH = "faiss_index"


# =========================
# CREATE VECTOR DB
# =========================
def create_vector_db(docs):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    documents = splitter.split_documents(docs)

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    db = FAISS.from_documents(documents, embeddings)
    db.save_local(FAISS_PATH)

    return db


# =========================
# LOAD VECTOR DB
# =========================
def load_vector_db():

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    return FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )


# =========================
# MULTILINGUAL RAG
# =========================
def chat_with_pdf(query, target_lang):

    if not os.path.exists(FAISS_PATH):
        return "Please upload document first."

    db = load_vector_db()

    # 🔥 Better retrieval
    docs = db.similarity_search(query, k=8)

    # Gemini model
    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3
    )

    chain = load_qa_chain(model, chain_type="stuff")

    result = chain(
        {
            "input_documents": docs,
            "question": query
        },
        return_only_outputs=True
    )

    answer = result["output_text"]

    # 🌍 Translate final answer
    translate_prompt = f"Translate this answer to {target_lang}:\n{answer}"
    final_answer = model.invoke(translate_prompt).content

    return final_answer