
# main.py (simple UI, sky-blue theme)
import os
import time
import shutil
import csv
from typing import List, Optional

import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.schema import Document

import requests
from bs4 import BeautifulSoup

# =========================
# Page config
# =========================
st.set_page_config(page_title="InfoScope AI — Document Analysis (OpenAI)", page_icon="🧠", layout="wide")

# =========================
# Professional warm theme
# =========================
st.markdown("""
<style>
:root{
  --bg:#f7f8f2;         /* soft off-white with green tint */
  --card:#fbfcf7;       /* slightly brighter for cards */
  --sidebar:#e8eddd;    /* light olive-tinted sidebar */
  --text:#1e2420;       /* dark neutral green-gray text */
  --muted:#667060;      /* muted olive-gray for secondary text */
  --accent:#708238;     /* classic olive accent */
  --border:#c8cfb5;     /* gentle sage border */
  --shadow:rgba(0,0,0,.06);
}

html,body,.stApp,div[data-testid="stAppViewContainer"]{
  background:var(--bg)!important; color:var(--text)!important;
}
div[data-testid="stHeader"]{
  background:var(--bg)!important; border-bottom:1px solid var(--border)!important;
}

/* Sidebar */
aside[data-testid="stSidebar"],section[data-testid="stSidebar"],div[aria-label="sidebar"]{
  background:var(--sidebar)!important; color:var(--text)!important; border-right:1px solid var(--border)!important;
}
aside[data-testid="stSidebar"] *,section[data-testid="stSidebar"] *,div[aria-label="sidebar"] *{
  color:var(--text)!important;
}

/* Main container + cards */
.main .block-container{ padding-top:2rem; padding-bottom:2rem; max-width:1100px; }
.infocard{
  background:var(--card); color:var(--text); border:1px solid var(--border);
  border-radius:16px; padding:18px 20px; box-shadow:0 6px 18px var(--shadow);
}

/* Typography */
.stMarkdown, p, li, label, span, h1, h2, h3, h4, h5, h6{ color:var(--text)!important; }
.small, .caption, .help, .stCaption{ color:var(--muted)!important; }

/* Links */
a, .source-link a{ color:var(--accent)!important; text-decoration:none; }
a:hover{ text-decoration:underline; }

/* Buttons */
.stButton>button{
  background:var(--card)!important; color:var(--text)!important;
  border:1px solid var(--border)!important; border-radius:10px; padding:.6rem 1rem;
  box-shadow:0 2px 6px var(--shadow);
}
.stButton>button:hover{ background:var(--accent)!important; color:#fff!important; border-color:var(--accent)!important; }

/* Inputs (text/number/select/textarea) */
input, textarea, select{
  background:var(--card)!important; color:var(--text)!important; border:1px solid var(--border)!important;
}
div[data-baseweb="select"]>div, .stTextInput>div>div>input, .stNumberInput input, textarea{
  background:var(--card)!important; color:var(--text)!important; border:1px solid var(--border)!important;
}

/* Number +/- buttons */
div[data-testid="stNumberInput"] button[aria-label="Increment"],
div[data-testid="stNumberInput"] button[aria-label="Decrement"]{
  background:var(--card)!important; color:var(--text)!important; border:1px solid var(--border)!important; box-shadow:none!important;
}
div[data-testid="stNumberInput"] button[aria-label="Increment"]:hover,
div[data-testid="stNumberInput"] button[aria-label="Decrement"]:hover{
  background:var(--accent)!important; border-color:var(--accent)!important; color:#fff!important;
}

/* File uploader */
div[data-testid="stFileUploader"], div[data-testid="stFileUploader"] *,
div[data-testid="stFileUploaderDropzone"]{
  background:var(--card)!important; color:var(--text)!important; border-color:var(--border)!important;
}
div[data-testid="stFileUploaderDropzone"]{ border:1px dashed var(--border)!important; border-radius:12px!important; }

/* Sliders */
.stSlider [data-baseweb="slider"]{ background:transparent!important; }
.stSlider [data-baseweb="slider"]>div{ background:#deecf8!important; border-radius:999px!important; } /* rail */
.stSlider [data-baseweb="slider"]>div>div:not([role="slider"]){ background:var(--accent)!important; } /* active */
.stSlider [role="slider"]{ background:#fff!important; border:2px solid var(--accent)!important; box-shadow:0 0 0 3px rgba(30,136,229,.18)!important; }

/* Tables */
.stDataFrame, .dataframe, table{ background:var(--card)!important; color:var(--text)!important; border:1px solid var(--border)!important; }
table th, table td{ border-color:var(--border)!important; }

/* Code blocks */
pre, code, kbd, samp{ background:#f4f9ff!important; color:#0b1220!important; border:1px solid var(--border)!important; }

/* Expanders & Tabs */
details, .st-expander{ background:var(--card)!important; color:var(--text)!important; border:1px solid var(--border)!important; }
.stTabs [data-baseweb="tab-list"]{ border-bottom:1px solid var(--border)!important; }
.stTabs [data-baseweb="tab"]{ color:var(--muted)!important; }
.stTabs [aria-selected="true"]{ color:var(--text)!important; border-bottom:2px solid var(--accent)!important; }

/* Divider */
.divider{ height:1px; background:linear-gradient(90deg, rgba(112,130,56,.05), rgba(112,130,56,.25), rgba(112,130,56,.05)); margin:1rem 0 1.5rem; }

/* Hero title polish */
.hero-title{
  font-size:1.9rem; margin-bottom:.25rem;
  background:linear-gradient(90deg, #2e8b57, #f57c00);
  -webkit-background-clip:text; -webkit-text-fill-color:transparent;
}
.hero-title::after{
  content:"";
  display:block;
  width:80px;
  height:3px;
  margin-top:6px;
  border-radius:2px;
  background:linear-gradient(90deg, #f57c00, #ffb74d);
}
.hero-subtitle{
  color:#6a7f6b;  /* base green tone */
  font-size:.95rem;
  margin-bottom:1rem;
}
.hero-subtitle strong{
  color:#f57c00;  /* optional orange highlight if you bold words */
}
</style>
""", unsafe_allow_html=True)

# =========================
# Constants & defaults
# =========================
load_dotenv()
INDEX_DIR = "faiss_store"
LEGACY_PKL = "faiss_store_openai.pkl"
DEFAULT_MODEL = os.environ.get("LLM_MODEL", "gpt-4o-mini")

DEFAULT_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
INTERNAL_HEADERS = {
    "User-Agent": DEFAULT_UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Cache-Control": "no-cache",
    "Pragma": "no-cache",
    "Referer": "https://www.google.com/",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}
INTERNAL_DELAY = 0.5
INTERNAL_TEMPERATURE = 0.3
INTERNAL_MAX_TOKENS = 800

# =========================
# Helpers
# =========================
def _valid_url(u: str) -> bool:
    import re
    return bool(u) and bool(re.match(r"^https?://[^\s]+$", u.strip()))

def _read_urls_from_upload(upload) -> List[str]:
    """Return a flat list of valid URLs from a .txt (one per line) or .csv (any column)."""
    try:
        raw = upload.read().decode("utf-8", errors="ignore")
        urls: List[str] = []

        if upload.name.lower().endswith(".csv"):
            reader = csv.reader(raw.splitlines())
            for row in reader:
                for cell in row:
                    cell = (cell or "").strip()
                    if _valid_url(cell):
                        urls.append(cell)
        else:
            # treat everything else as plain text
            for line in raw.splitlines():
                line = (line or "").strip()
                if _valid_url(line):
                    urls.append(line)

        # dedupe while preserving order
        return list(dict.fromkeys(urls))
    except Exception:
        return []

def _fallback_request(url: str, headers: dict) -> Optional[Document]:
    try:
        r = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
        if r.status_code >= 400:
            return None
        soup = BeautifulSoup(r.text, "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()
        text = soup.get_text(" ", strip=True)
        if not text:
            return None
        return Document(page_content=text, metadata={"source": url})
    except Exception:
        return None

def _load_with_best_effort(urls: List[str], headers: dict, delay: float = INTERNAL_DELAY) -> List[Document]:
    docs: List[Document] = []
    for i, u in enumerate(urls):
        if i > 0 and delay > 0:
            time.sleep(delay)
        try:
            loader = WebBaseLoader(web_paths=[u], header_template=headers)
            docs.extend(loader.load())
        except Exception:
            fb = _fallback_request(u, headers)
            if fb:
                docs.append(fb)
    return docs

@st.cache_resource(show_spinner=False)
def _build_vectorstore_from_urls(urls: List[str], headers: dict) -> FAISS:
    raw_docs = _load_with_best_effort(urls, headers=headers, delay=INTERNAL_DELAY)
    if not raw_docs:
        raise RuntimeError("No documents could be fetched from the provided URLs.")
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    docs = splitter.split_documents(raw_docs)
    embeddings = OpenAIEmbeddings()
    vs = FAISS.from_documents(docs, embeddings)
    vs.save_local(INDEX_DIR)
    return vs

def _clear_index():
    removed = False
    if os.path.isdir(INDEX_DIR):
        shutil.rmtree(INDEX_DIR); removed = True
    if os.path.exists(LEGACY_PKL):
        os.remove(LEGACY_PKL); removed = True
    return removed

def _load_vectorstore_local() -> Optional[FAISS]:
    try:
        embeddings = OpenAIEmbeddings()
    except Exception as e:
        st.error(f"Embeddings init failed: {e}")
        return None
    if os.path.isdir(INDEX_DIR):
        try:
            return FAISS.load_local(INDEX_DIR, embeddings=embeddings, allow_dangerous_deserialization=True)
        except AttributeError as e:
            if "fields_set" in str(e):
                try:
                    shutil.rmtree(INDEX_DIR)
                except Exception:
                    pass
                return None
            st.warning(f"Could not load index: {e}")
        except Exception as e:
            st.warning(f"Could not load index: {e}")
    return None

def _simple_rag_answer(vectorstore: FAISS, question: str, temperature: float = INTERNAL_TEMPERATURE, max_tokens: int = INTERNAL_MAX_TOKENS):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 6})
    docs = retriever.get_relevant_documents(question)
    context = "\n\n".join([d.page_content for d in docs])
    llm = ChatOpenAI(model=DEFAULT_MODEL, temperature=temperature, max_tokens=max_tokens)
    prompt = (
        "Answer concisely using ONLY the context. If info is missing, say so briefly.\n\n"
        f"<context>\n{context}\n</context>\n\nQuestion: {question}"
    )
    resp = llm.invoke(prompt)
    ans = getattr(resp, "content", str(resp))
    sources = list({d.metadata.get("source") for d in docs if d.metadata.get("source")})
    return {"answer": ans, "sources": sources}

# =========================
# Sidebar (simplified - URLs and Text Files only)
# =========================
with st.sidebar:
    st.markdown("### Data Sources")
    st.caption("Choose your input method:")
    
    # Input method selection
    input_method = st.radio(
        "Select input method:",
        ["URLs", "Text Files"],
        key="input_method_selector",
        help="URLs: Paste article URLs | Text Files: Upload .txt files"
    )
    
    urls: List[str] = []
    text_documents: List[Document] = []
    
    # Clear any cached state when switching modes
    if input_method == "URLs":
        st.markdown("#### 📰 Article URLs")
        st.caption("Paste URLs and/or upload a .txt/.csv file. All will be combined.")
        st.info("🔗 URL Mode: Enter URLs manually or upload a file with URLs")

        # Typed URL inputs (1–10 boxes)
        url_count = st.number_input("Number of URL fields", min_value=1, max_value=10, value=3, step=1)
        typed_urls: List[str] = []
        for i in range(int(url_count)):
            typed_urls.append(st.text_input(f"URL {i+1}", key=f"url_{i}"))

        # Process only typed URLs (no file upload in URL mode)
        urls = [u.strip() for u in typed_urls if _valid_url((u or "").strip())]
        
        # Show combined URLs count
        if urls:
            st.info(f"Total URLs to process: {len(urls)}")
    
    elif input_method == "Text Files":
        st.markdown("#### 📄 Text Files")
        st.caption("Upload .txt files to analyze. Each file will be processed as a separate document.")
        st.info("📄 Text Mode: Upload .txt files to analyze their content")
        
        uploaded_files = st.file_uploader(
            "Upload text files", 
            type=["txt"], 
            accept_multiple_files=True,
            key="text_file_uploader",
            help="Upload one or more .txt files"
        )
        
        if uploaded_files:
            for file in uploaded_files:
                try:
                    content = file.read().decode("utf-8", errors="ignore")
                    if content.strip():
                        doc = Document(
                            page_content=content.strip(),
                            metadata={"source": f"uploaded_file_{file.name}"}
                        )
                        text_documents.append(doc)
                except Exception as e:
                    st.error(f"Error reading {file.name}: {e}")
            
            if text_documents:
                st.success(f"Loaded {len(text_documents)} text file(s).")

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    colA, colB = st.columns(2)
    with colA:
        process_clicked = st.button("⚙️ Build / Refresh Index", use_container_width=True)
    with colB:
        clear_clicked = st.button("🧹 Clear Saved Index", use_container_width=True)

# =========================
# Header
# =========================
st.markdown(
    """
    <div class="infocard">
        <div class="hero-title">InfoScope AI — Intelligent Document Analysis Engine</div>
        <div class="hero-subtitle">Analyze URLs or upload text files. Build a semantic index and ask questions with citations.</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# =========================
# Index management
# =========================
status = st.empty()
vectorstore: Optional[FAISS] = None

if clear_clicked:
    removed = _clear_index()
    status.info("Saved index cleared." if removed else "No saved index found.")

if process_clicked:
    all_documents = []
    
    # Process URLs if provided
    if input_method == "URLs":
        valid_urls = [u.strip() for u in urls if _valid_url(u)]
        if not valid_urls:
            status.error("Please provide at least one valid URL (http/https).")
        else:
            with st.spinner("Fetching pages and building FAISS index..."):
                raw_docs = _load_with_best_effort(valid_urls, headers=INTERNAL_HEADERS, delay=INTERNAL_DELAY)
                if not raw_docs:
                    status.error("No content fetched. Try different URLs.")
                else:
                    all_documents.extend(raw_docs)
    
    # Process text documents if provided
    elif input_method == "Text Files":
        if not text_documents:
            status.error("Please upload text files.")
        else:
            all_documents.extend(text_documents)
    
    # Build index if we have documents
    if all_documents:
        with st.spinner("Building FAISS index..."):
            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
            docs = splitter.split_documents(all_documents)
            embeddings = OpenAIEmbeddings()
            vectorstore = FAISS.from_documents(docs, embeddings)
            vectorstore.save_local(INDEX_DIR)
            
            source_type = "URL(s)" if input_method == "URLs" else "text document(s)"
            status.success(f"Indexed {len(all_documents)} {source_type}; total chunks: {len(docs)}")

if vectorstore is None:
    vectorstore = _load_vectorstore_local()

# =========================
# Q&A
# =========================
st.markdown("#### Ask a question about the indexed articles")
question = st.text_input("Your question", placeholder="e.g., What are the key risks mentioned across these articles?")
if st.button("🔎 Ask"):
    if not question.strip():
        st.warning("Please enter a question.")
    elif vectorstore is None:
        st.info("No index is loaded. Add URLs and click **Build / Refresh Index** first.")
    else:
        with st.spinner("Thinking…"):
            result = _simple_rag_answer(vectorstore, question)
        st.markdown("### Answer")
        st.markdown(f'<div class="infocard">{result.get("answer","").strip()}</div>', unsafe_allow_html=True)
        sources = result.get("sources") or []
        if sources:
            st.markdown("#### Sources")
            for s in sources:
                st.markdown(f"- <a href='{s}' target='_blank'>{s}</a>", unsafe_allow_html=True)
        else:
            st.caption("No explicit source URLs were found in the retrieved context.")
