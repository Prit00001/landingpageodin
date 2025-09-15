from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import pickle
import networkx as nx
import requests
from bs4 import BeautifulSoup

# Optional intelligent matching
from backend.semantic.semantic_search import search_answer
from backend.utils.wikipedia_fallback import get_wiki_fallback

# Initialize app
app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with your frontend domain if hosted
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load knowledge graph
try:
    graph_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'graph.gpickle')
    with open(graph_path, 'rb') as f:
        G = pickle.load(f)
    print("✅ Graph loaded successfully.")
except Exception as e:
    print("❌ Failed to load graph:", e)
    G = None

# Request model
class Query(BaseModel):
    question: str

@app.post("/ask")
def ask_question(query: Query):
    q = query.question.strip().lower()

    # 1️⃣ Graph-Based Match
    if G:
        for node in G.nodes():
            if node.lower() in q:
                neighbors = list(G.neighbors(node))
                if neighbors:
                    return {"answer": f"{node} is related to: {', '.join(neighbors)}"}
    
    # 2️⃣ Semantic Search (using sentence-transformers)
    semantic_result = search_answer(query.question)
    if semantic_result:
        return {"answer": semantic_result}

    # 3️⃣ Live Web Search (NASA, MOSDAC, ESA)
    urls = [
        "https://www.nasa.gov",
        "https://www.mosdac.gov.in",
        "https://www.esa.int"
    ]
    for url in urls:
        try:
            res = requests.get(url, timeout=10)
            soup = BeautifulSoup(res.text, "html.parser")
            paragraphs = soup.find_all("p")
            for p in paragraphs:
                text = p.get_text().strip()
                if query.question.split()[0].lower() in text.lower():
                    return {"answer": text}
        except Exception as e:
            print(f"Error scraping {url}: {e}")

    # 4️⃣ Wikipedia fallback
    wiki_info = get_wiki_fallback(query.question)
    return {"answer": f"(Fallback from Wikipedia) {wiki_info}"}

@app.get("/hello")
def say_hello():
    return {"message": "Hello from your full AI Help Bot!"}
