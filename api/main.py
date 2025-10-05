from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import chromadb
from langchain.embeddings.openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Initialize ChromaDB client and collection
client = chromadb.Client()
collection = client.get_or_create_collection("vectorbrain")

# Initialize OpenAI Embeddings
embeddings = OpenAIEmbeddings()

class Document(BaseModel):
    text: str

class SearchQuery(BaseModel):
    query: str
    top_k: int = 5

@app.post("/index")
def index_document(doc: Document):
    try:
        embedding = embeddings.embed_query(doc.text)
        collection.add(
            embeddings=[embedding],
            documents=[doc.text],
            ids=[str(hash(doc.text))]
        )
        return {"message": "Document indexed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search")
def search(query: SearchQuery):
    try:
        query_embedding = embeddings.embed_query(query.query)
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=query.top_k
        )
        return {"results": results["documents"][0]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

