from sentence_transformers import SentenceTransformer, util
import json

model = SentenceTransformer('all-MiniLM-L6-v2')

def load_knowledge():
    with open("data/raw_text.txt", "r") as f:
        lines = f.readlines()
    return [line.strip() for line in lines if line.strip()]

corpus = load_knowledge()
corpus_embeddings = model.encode(corpus, convert_to_tensor=True)

def search_answer(query, top_k=1):
    query_embedding = model.encode(query, convert_to_tensor=True)
    hits = util.semantic_search(query_embedding, corpus_embeddings, top_k=top_k)
    if hits and hits[0]:
        idx = hits[0][0]['corpus_id']
        return corpus[idx]
    return None
