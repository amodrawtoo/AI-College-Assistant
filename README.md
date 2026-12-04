# AI College Assistant (Generative AI Document Q&A)

An end-to-end Python **Generative AI & Document-Grounded Study Assistant** built with **Streamlit** and the **Google Gemini API**. It ingests multi-subject college PDFs and answers student questions grounded directly in course materials.

## Key Features
* **Multi-PDF Context Ingestion:** Automatically loads and uploads subject-specific study PDFs (`pdfs/`) using the Gemini File API (`client.files.upload`).
* **Subject-Aware Study Mode:** Interactive sidebar selector supporting *Prompt Engineering*, *Math*, *Science*, *History*, and *Computer Science*.
* **Stateful Conversational Memory:** Maintains multi-turn chat sessions (`st.session_state`) with one-click chat reset.

## Tech Stack
* **Language:** Python 3.14
* **Frontend UI:** Streamlit
* **AI / LLM Backend:** Google GenAI SDK (Gemini API)

## How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd AI-College-Assistant
   ```
2. **Install dependencies:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Add your Gemini API key:**
   Create `.streamlit/secrets.toml` and add:
   ```toml
   GEMINI_API_KEY = "your_api_key_here"
   ```
4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

## Author
**Amod Sanjay Rawtoo** — Artificial Intelligence & Machine Learning (DVCOE, DBATU)
