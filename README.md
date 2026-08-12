# 📚 RAG Document Assistant

A production-oriented Retrieval-Augmented Generation (RAG) application that allows users to upload documents, index their contents, and ask questions based strictly on the uploaded documents.

The project was built with a focus on demonstrating a complete RAG pipeline rather than simply calling an LLM API. It includes document ingestion, chunking, embeddings, persistent vector storage, semantic retrieval, conversation memory, document filtering, LLM-based answer generation, a FastAPI backend, and a Streamlit frontend.

---

## ✨ Features

- 📄 Upload PDF and TXT documents
- 🔍 Extract text from uploaded documents
- ✂️ Split documents into overlapping chunks
- 🧠 Generate vector embeddings for document chunks
- 🗄️ Store embeddings persistently using ChromaDB
- 🔎 Semantic similarity search
- 🤖 Generate answers using an LLM
- 💬 Conversation memory
- 📑 Display retrieved source chunks
- 🎯 Filter retrieval by selected documents
- 🗑️ Delete individual documents
- 🗑️ Delete all indexed documents
- 🌐 REST API using FastAPI
- 🖥️ Interactive UI using Streamlit
- 🐳 Docker support
- 🔐 Environment-based API configuration
- 📦 Reproducible Python dependencies

---

# 🏗️ Architecture

The application follows a modular RAG architecture:

```text
                         ┌─────────────────────┐
                         │    Streamlit UI     │
                         │                     │
                         │  Upload / Chat /    │
                         │  Documents / Filter │
                         └──────────┬──────────┘
                                    │
                                    │ HTTP
                                    ▼
                         ┌─────────────────────┐
                         │      FastAPI        │
                         │       Backend       │
                         └──────────┬──────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
                    ▼                               ▼
             ┌──────────────┐                ┌──────────────┐
             │  Ingestion   │                │   RAG Chain  │
             │              │                │              │
             │ Loader       │                │ Retrieval    │
             │ Chunker      │                │ + Prompt     │
             │ Embedder     │                │ + LLM        │
             │ Indexer      │                │ + Memory     │
             └──────┬───────┘                └──────┬───────┘
                    │                               │
                    ▼                               ▼
             ┌──────────────┐                ┌──────────────┐
             │  ChromaDB    │                │  OpenRouter  │
             │              │                │              │
             │ Persistent   │                │ Embeddings   │
             │ Vector Store │                │ + LLM        │
             └──────────────┘                └──────────────┘
```
## 🔄 RAG Pipeline
```text
Document
   │
   ▼
Loader
   │
   ▼
Text Extraction
   │
   ▼
Chunking
   │
   ▼
Embedding Generation
   │
   ▼
ChromaDB
   │
   │
   │        User Question
   │              │
   │              ▼
   │        Query Embedding
   │              │
   └──────────────┤
                  ▼
           Vector Retrieval
                  │
                  ▼
          Document Filtering
                  │
                  ▼
          Retrieved Context
                  │
                  ▼
          Prompt Construction
                  │
                  ▼
                LLM
                  │
                  ▼
               Answer
                  │
                  ▼
          Answer + Sources
```

## 🧩 Project Structure
```text
Rag-Prj/
│
├── backend/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── chat.py
│   │   │   ├── documents.py
│   │   │   └── upload.py
│   │   │
│   │   ├── dependencies.py
│   │   ├── main.py
│   │   └── schemas.py
│   │
│   ├── generation/
│   │   ├── llm.py
│   │   ├── memory.py
│   │   ├── prompt.py
│   │   └── rag_chain.py
│   │
│   ├── ingestion/
│   │   ├── chunker.py
│   │   ├── embedder.py
│   │   ├── indexer.py
│   │   └── loader.py
│   │
│   ├── retrieval/
│   │   ├── retriever.py
│   │   └── vector_store.py
│   │
│   ├── client.py
│   └── config.py
│
├── frontend/
│   ├── api.py
│   ├── app.py
│   ├── chat.py
│   ├── sidebar.py
│   └── uploader.py
│
├── data/
│   ├── uploads/
│   └── chroma_db/
│
├── tests/
│
├── .env
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── pytest.ini
├── requirements.txt
└── README.md
```
## 🛠️ Technologies

##### Backend
* Python
* FastAPI
* Uvicorn
* Pydantic
* Pydantic Settings

##### RAG
* OpenAI-compatible API
* OpenRouter
* ChromaDB
* Vector embeddings
* Semantic retrieval

##### Document Processing
* PyMuPDF for PDF processing
* Custom text processing and chunking

##### Frontend
* Streamlit
* Requests

##### Deployment
* Docker
* Docker Compose


## 🤖 Models

##### Embedding Model
* openai/text-embedding-3-small

##### LLM
* openai/gpt-4o-mini

## 🐳 Running with Docker
Make sure Docker Desktop is running.
Build the containers: docker compose build
Start the application: docker compose up

before running set an api key in your .env

## 📤 Document Upload
The application currently accepts:

.pdf
.txt

When a document is uploaded:

1. The file is validated.
2. The original file is stored in data/uploads/.
3. Text is extracted.
4. The document is split into chunks.
5. Embeddings are generated.
6. Chunks and metadata are stored in ChromaDB.
7. The document becomes available for retrieval.

## ✂️ Chunking
Documents are divided into smaller overlapping pieces.

Current configuration:

Chunk size:     500
Overlap:         50

The overlap helps preserve context between neighboring chunks.

For example:

Chunk 1:
A B C D E F G H I J

Chunk 2:
I J K L M N O P Q R

The overlapping region helps prevent information from being lost at chunk boundaries.

## 🧠 Embeddings
Each document chunk is converted into a numerical vector using the configured embedding model.

Conceptually:
```text
Text Chunk
    │
    ▼
Embedding Model
    │
    ▼
[0.012, -0.183, 0.492, ...]
```
The resulting vector represents the semantic meaning of the text.

The same embedding process is applied to user questions.

## 🔎 Retrieval
When a user asks a question:
```text
Question
   │
   ▼
Query Embedding
   │
   ▼
Vector Similarity Search
   │
   ▼
Top-K Relevant Chunks
```
The current default value is:

TOP_K = 5

Only the most relevant chunks are passed to the generation stage.

## 🎯 Document Filtering

The application supports restricting retrieval to selected documents.

For example, if the user has:

company_handbook.pdf
engineering_guide.txt
product_document.pdf

the user can select specific documents.

The retrieval process then considers only the selected sources.

This helps prevent unrelated documents from influencing the answer.

## 💬 Conversation Memory
The application maintains conversation history.

This allows follow-up questions such as:

User:
Who is the CEO?

Assistant:
Sarah Johnson is the CEO.

User:
Where is she located?

The second question can use the previous conversation to understand who "she" refers to, while still grounding the answer in retrieved document context.

## 🤖 Answer Generation
The RAG chain combines:

Conversation history
Retrieved document chunks
Current user question

and constructs the prompt sent to the LLM.

The generation pipeline is:
```text
Question
   +
Conversation History
   +
Retrieved Context
   │
   ▼
Prompt
   │
   ▼
LLM
   │
   ▼
Answer
```
## 🛡️ Grounded Answers
The system prompt instructs the model to answer only from the retrieved context.

If the information cannot be found, the assistant responds with:

I couldn't find that information in the uploaded documents.

This is intended to reduce hallucination and keep answers grounded in the uploaded documents.

## 🗄️ Vector Database
ChromaDB is configured as a persistent vector store.

The database is stored locally under:

data/chroma_db/

Uploaded source documents are stored under:

data/uploads/

Therefore, the application does not need to recreate the vector index every time it starts.

Previously indexed documents remain available as long as the corresponding persistent data is retained.

## 🖥️ Frontend
The Streamlit frontend provides:

Document upload
Indexed document listing
Document deletion
Document selection/filtering
Chat interface
Conversation history
Retrieved source display
Clear chat functionality

The frontend communicates with the FastAPI backend through HTTP requests.
```text
Streamlit
    │
    │ HTTP
    ▼
FastAPI
    │
    ▼
RAG Backend
```
## 📦 Dependencies
All Python dependencies are listed in:

requirements.txt

Install them with:

pip install -r requirements.txt

## Project Status
The current implementation has been tested end-to-end locally and through Docker.

The Dockerized application has been verified to:

* start successfully
* expose the FastAPI backend
* expose the Streamlit frontend
* accept document uploads
* index uploaded documents
* retrieve relevant document context
* generate answers through OpenRouter
* display retrieved sources
* filter retrieval by selected documents
* maintain conversation context
* delete documents
* persist application data through Docker storage

## Author
##### Abolfazl Bayati
This project was developed as a practical implementation of a Retrieval-Augmented Generation system, with emphasis on understanding and implementing the complete pipeline from document ingestion to retrieval and grounded answer generation.