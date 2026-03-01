# AI Leadership Insight & Decision Agent

## Overview
This project implements a Retrieval-Augmented Generation (RAG) system
that answers leadership-level questions using internal company documents.

## Features
- Document ingestion (PDF/TXT)
- Vector search (FAISS)
- Grounded executive responses
- Revenue trend visualization
- Evaluation pipeline
- Validation dataset

## Assumptions
- Documents are in PDF/TXT format.
- Leadership questions are natural language.
- OpenAI API key will be provided by reviewers.
- If data is not found, system returns factual fallback.

## Setup

1. Clone repo
2. Create virtual environment 
3. Install dependencies:
   pip install -r requirements.txt
4. Add your API key in `.env`
5. Ingest documents:
   python -m app.ingest
6. Start server:
   uvicorn app.main:app --reload

## API Endpoint (URL : http://127.0.0.1:8000/docs#/)

POST /ask

{
  "question": "What is our revenue trend?"
}
