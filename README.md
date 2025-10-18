# 🎓 InfoScope AI — Intelligent News Insight Engine

> *“Empowering readers to understand, summarize, and question complex educational articles — intelligently.”*

![Demo GIF](assets/preview.gif)

---

## 📘 Overview

**InfoScope AI** is an intelligent web application that allows users to:
- Load and analyze multiple educational or news articles.
- Build a **semantic index** of the content using transformer embeddings.
- Ask **natural-language questions** and receive cited answers grounded in source text.
- Generate **simple**, **complex**, and **summary-style** comprehension questions automatically — ideal for education, journalism, and research use cases.

This project demonstrates practical use of **LLM-powered document retrieval**, **semantic search**, and **Q&A generation** pipelines, blending *AI* and *education* technology seamlessly.

---

## 🌐 Live Demo

▶️ **YouTube Demo:** [Watch Here](https://www.youtube.com/watch?v=YOUR_VIDEO_ID)




---

## 🧠 Core Features

- **Multi-URL Fetching:** Input multiple article URLs at once — auto-scraping and preprocessing text.
- **Semantic Indexing:** Uses vector embeddings (FAISS / SentenceTransformer) for efficient retrieval.
- **Interactive Q&A:** Asks contextually aware questions and provides cited answers.
- **Question Generation:** Auto-creates comprehension questions — simple, inferential, and summary types.
- **Clean UI:** Minimalistic interface built with *Streamlit* (custom color themes supported).
- **Local Persistence:** Optionally saves user sessions and query history for later review.

---

## 🏗️ Tech Stack

| Layer | Tools / Frameworks |
|:------|:-------------------|
| **Frontend** | Streamlit, HTML/CSS (custom themes) |
| **Backend** | Python 3.12 · LangChain · OpenAI / Gemini LLMs |
| **Storage / Indexing** | FAISS · Pickle / JSON |
| **Data Processing** | BeautifulSoup · Requests · Pandas |
| **Visualization** | Matplotlib / Streamlit components |

---

## ⚙️ Installation & Run

```bash
# 1️⃣ Clone the repository
git clone https://github.com/yourusername/InfoScopeAI.git
cd InfoScopeAI

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Run the Streamlit app
streamlit run app.py
