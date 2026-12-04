# ⚡ Recap AI | Video Intelligence

**Recap AI** is an AI-powered video intelligence assistant that turns long videos, meetings, and lectures into structured summaries, actionable insights, searchable Q&A, and exportable PDF reports.

---

## ✨ Features

- **Multi-Source Input:** Process YouTube URLs or local video/audio files.
- **Automated Transcription:** Converts speech to text for downstream analysis.
- **Smart Summarization:** Generates concise titles and structured summaries.
- **Insight Extraction:** Automatically extracts:
  - Action items
  - Key decisions
  - Open questions
- **RAG-Powered Q&A:** Chat directly with the video content using a local vector database (`vector_db`).
- **SQLite Caching:** Caches processed results in `recap_cache.db` for instant retrieval.
- **PDF Export:** Export summaries and extracted insights as clean PDF reports.

---

## 🛠️ Tech Stack

- **Frontend / UI:** Streamlit
- **Core Pipeline:** Python (`core/transcriber.py`, `core/summarizer.py`, `core/extractor.py`, `core/rag_engine.py`, `core/vector_store.py`)
- **Utilities:** Audio processing (`utils/audio_processor.py`), SQLite caching (`utils/database.py`), PDF export (`utils/exporter.py`)

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/nikukaushik001/Recap-AI-Video-Assistant.git
cd Recap-AI-Video-Assistant
```

### 2. Install dependencies
```bash
pip install -r Requirements.txt
```

### 3. Configure environment variables
Create a `.env` file in the project root with your required API keys.

### 4. Run the application
```bash
streamlit run app.py
```

---

## 📁 Project Structure

```text
├── app.py                  # Main Streamlit application
├── Requirements.txt        # Python dependencies
├── core/
│   ├── transcriber.py      # Speech-to-text transcription
│   ├── summarizer.py       # Title & summary generation
│   ├── extractor.py        # Action items, decisions & questions extraction
│   ├── rag_engine.py       # RAG Q&A chain
│   └── vector_store.py     # Vector database management
└── utils/
    ├── audio_processor.py  # Video/audio input handling
    ├── database.py         # SQLite caching & history
    └── exporter.py         # PDF report generation
```
