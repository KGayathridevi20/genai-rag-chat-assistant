# GenAI RAG Chat Assistant

## Overview
This project implements a production-style GenAI chat assistant using Retrieval-Augmented Generation (RAG).

The system retrieves relevant knowledge from documents and injects it into the prompt before generating responses.

## Tech Stack
Python
Flask
Sentence Transformers
OpenAI API
HTML

## Features
- Embedding-based document retrieval
- Cosine similarity search
- Context-aware response generation
- Chat interface
- Conversation history handling

## Architecture
User → Flask API → Query Embedding → Vector Search → Context Retrieval → LLM Response

## Project Structure
genai-rag-chat-assistant
│
├── backend
│   ├── app.py
│   └── rag_pipeline.py
│
├── frontend
│   └── index.html
│
├── docs.json
├── requirements.txt
└── README.md

## API Endpoint

POST /api/chat

Request

{
"sessionId": "abc123",
"message": "How can I reset my password?"
}

Response

{
"reply": "Users can reset their password from Settings > Security.",
"tokensUsed": 120,
"retrievedChunks": 3
}

## RAG Workflow
1. Documents are chunked and embedded
2. User query is embedded
3. Vector similarity search retrieves relevant chunks
4. Retrieved context is injected into the LLM prompt
5. Model generates grounded response

## How to Run

Install dependencies:

pip install -r requirements.txt

Run backend:

python backend/app.py

Open frontend:

frontend/index.html

## Example Query
How can I reset my password?

Example Response
Users can reset their password from Settings > Security.
