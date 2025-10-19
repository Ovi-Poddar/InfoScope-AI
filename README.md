# 🎓 InfoScope AI — Intelligent News Insight Engine

> *“Empowering readers to understand, summarize, and question complex educational articles — intelligently.”*

![Demo GIF](assets/preview.gif)

---

## 📘 Overview

**InfoScope AI** is an intelligent web application that allows users to:

Provide multiple article URLs or upload a text file as input.

Automatically fetch and preprocess the text content from those sources.

Build a semantic index of the collected data using vector embeddings.

Ask any question in natural language, and receive context-grounded answers with citations drawn from the indexed content.

This project showcases practical use of LLM-powered document retrieval, semantic search, and contextual question answering, combining AI and information discovery into one unified tool.

---


## 🌐 Live Demo

▶️ **YouTube Demo:** [Watch Here](https://youtu.be/XPfo9zgLo1s)

---

## 🧠 Core Features

**Two Input Options:**
Accepts either multiple URLs or a .txt file containing article links or textual content.

**Semantic Indexing:**
Uses transformer-based embeddings (FAISS / OpenAI) for deep semantic similarity search.

**Context-Aware Q&A:**
Users can type any question and get accurate answers with source citations based on indexed materials.

**Elegant UI:**
Built with Streamlit, supporting multiple professional color themes (sky-blue, orange, plant-green).

**Offline Reuse:**
Saves local FAISS index for faster reloading without repeated web fetches.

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
git clone https://github.com/Ovi-Poddar/InfoScope-AI.git
cd InfoScopeAI

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Run the Streamlit app
streamlit run app.py


