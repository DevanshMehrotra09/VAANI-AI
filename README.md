# 📄 VAANI AI – PDF Chat Application

VAANI AI is a Streamlit-based web application that allows users to interact with PDF documents using natural language. It leverages LangChain and Google Generative AI to enable intelligent question-answering from uploaded PDFs.

---

## 🚀 Features

* 📂 Upload PDF documents
* 🤖 Ask questions based on PDF content
* 🔍 Semantic search using embeddings
* 💬 Conversational chat interface
* ⚡ Fast and interactive UI using Streamlit

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **LLM Framework:** LangChain
* **Embeddings & LLM:** Google Generative AI (Gemini)
* **Vector Store:** FAISS / In-memory (depending on implementation)

---

## 📁 Project Structure

```
VAANI_AI/
│── app.py                  # Main Streamlit app
│── config.py               # API setup and configuration
│── doc_chat_module.py      # Core logic for PDF processing and chat
│── requirements.txt        # Dependencies
│── README.md               # Project documentation
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd VAANI_AI
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install streamlit langchain==0.1.16 langchain-community==0.0.32 langchain-google-genai==0.0.6 google-generativeai
```

---

### 4️⃣ Set API Key

Create a `.env` file or add in code:

```
GOOGLE_API_KEY=your_api_key_here
```

---

### 5️⃣ Run the application

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. User uploads a PDF
2. Text is extracted and split into chunks
3. Embeddings are generated using Google AI
4. Data is stored in a vector database
5. User asks questions → relevant chunks retrieved
6. LLM generates contextual answers

---

## ⚠️ Notes

* Ensure correct dependency versions to avoid compatibility issues
* The project uses older LangChain APIs (`0.1.x`)
* `google.generativeai` is deprecated but still functional

---

## 📌 Future Improvements

* Upgrade to latest LangChain APIs
* Add multi-PDF support
* Improve UI/UX
* Add chat history memory
* Deploy on cloud (Streamlit Cloud / AWS)

---

## 👨‍💻 Author

**Devansh Mehrotra**

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
