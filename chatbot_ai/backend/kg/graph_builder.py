import pickle
import os
import spacy
import networkx as nx
from backend.nlp.entity_extractor import extract_entities

nlp = spacy.load("en_core_web_sm")

def build_graph(text):
    G = nx.Graph()
    doc = nlp(text)

    for sent in doc.sents:
        entities = extract_entities(sent.text)
        for i in range(len(entities)):
            for j in range(i + 1, len(entities)):
                e1, l1 = entities[i]
                e2, l2 = entities[j]
                if e1 != e2:
                    G.add_node(e1, label=l1)
                    G.add_node(e2, label=l2)
                    G.add_edge(e1, e2, relation="related_in_sentence")

    return G

if __name__ == "__main__":
    with open("data/raw_text.txt", "r", encoding="utf-8") as f:
        content = f.read()
    G = build_graph(content)
    graph_path = os.path.join("data", "graph.gpickle")
with open(graph_path, "wb") as f:
    pickle.dump(G, f)
    print("✅ Graph rebuilt with improved entity relations.")
