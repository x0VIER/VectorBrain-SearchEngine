_# VectorBrain-SearchEngine

A semantic vector database app using ChromaDB + OpenAI embeddings for instant knowledge retrieval.

![VectorBrain-SearchEngine Cover](images/cover.png)

## 🚀 Features

- **Semantic Search**: Find information based on meaning, not just keywords.
- **Real-Time Indexing**: Add new documents and have them instantly available for search.
- **OpenAI Embeddings**: High-quality text embeddings for accurate search results.
- **FastAPI Backend**: A high-performance API for indexing and searching.

## 🛠️ Tech Stack

- **Python**: Core programming language.
- **FastAPI**: For the high-performance API.
- **ChromaDB**: As the vector database for storing and searching embeddings.
- **OpenAI API**: For generating text embeddings.
- **FAISS**: For efficient similarity search.

## 📦 Installation

```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
```

## Usage

1.  **Set API Key**: Add your OpenAI API key to a `.env` file.
2.  **Run the API**: Use uvicorn to start the FastAPI server.
3.  **Index Documents**: Use the `/index` endpoint to add documents to the database.
4.  **Search**: Use the `/search` endpoint to perform semantic searches.
_
