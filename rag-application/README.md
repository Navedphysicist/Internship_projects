# RAG Application

A Retrieval-Augmented Generation (RAG) application for querying personal documents like company policy documents. Upload PDF or text files and ask questions about them using Google Gemini AI.

## Features

- Upload PDF or text files
- Process and index documents using PostgreSQL with pgvector
- Ask questions about your documents
- One document per session (simpler workflow)

## Setup

### Prerequisites

1. PostgreSQL database with pgvector extension enabled
2. Google Gemini API key (for LLM generation)
3. OpenAI API key (for text embeddings)

### Installation

1. Clone or download this repository

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up PostgreSQL with pgvector:
   - Ensure PostgreSQL version >= 14
   - Enable pgvector extension:
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

5. Create `.env` file:
```bash
cp .env.example .env
```

6. Edit `.env` with your credentials:
```
GOOGLE_API_KEY=your_google_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
POSTGRES_CONNECTION_STRING=postgresql+psycopg://user:password@host:port/database
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser to the URL shown (usually http://localhost:8501)

3. Upload a document:
   - Click "Choose a file" and select a PDF or text file
   - Enter a unique document ID/name
   - Click "Process Document"

4. Ask questions:
   - Enter your question in the text input
   - Click "Ask Question"
   - View the answer

## Project Structure

- `app.py` - Streamlit UI and main application flow
- `chains.py` - RAG chain logic (document processing, retrieval, generation)
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Notes

- Each document gets its own collection in PostgreSQL (named by document ID)
- Documents are chunked into 300-character pieces with 10-character overlap
- The system retrieves 4 most relevant chunks for each question
- Uses OpenAI text-embedding-3-small for embeddings
- Uses Google Gemini 2.5 Flash model for generation





