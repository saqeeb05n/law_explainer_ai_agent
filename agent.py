import json
from utils.ollama_interface import ollama_query

def explain_law(query):
    with open("data/constitution.json") as f:
        laws = json.load(f)
    
    # Simple keyword match (later replace with embeddings)
    found = next(((k, v) for k, v in laws.items() if k.lower() in query.lower()), None)
    
    if not found:
        return {"original": "Not found", "explanation": "No law found."}
    
    article, text = found
    prompt = f"Explain the following law in simple, clear language:\n\n{text}"
    
    response = ollama_query(prompt)
    return {"original": text, "explanation": response}
