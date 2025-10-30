# Law Explainer AI Agent  
An offline AI-powered assistant for explaining laws and constitutional articles in simple language. Built with Python, local LLMs using Ollama and a web UI via Streamlit.
<img width="1919" height="911" alt="image" src="https://github.com/user-attachments/assets/6416dec1-9379-4f59-977c-82af11e85146" />

## Why this project  
Many legal statutes, constitutional articles and rights are written in dense, legal-ese language and are difficult for non-lawyers to understand.  
This project aims to:  
- Allow users to **ask in plain English** (or other language) about a law or article (e.g., *“Explain Article 24”*)  
- Retrieve the **original text** of that law/article from a local knowledge base  
- Use a local LLM (via Ollama) to **generate a clear, conversational explanation**  
- Present both parts (original + explanation) in a simple web UI  
- Operate fully locally/privacy-preserving (no remote API calls required)

## Features  
- Simple input field: “Ask about a law or article”  
- Keyword-based retrieval of relevant article/law from a JSON data file  
- Explanation via local LLM (Ollama)  
- Web interface built using Streamlit  
- Easy to extend: add more articles, expand to other statutes, add semantic retrieval later  

## Tech Stack  
- **Backend / agent logic**: Python  
- **LLM engine**: Ollama (runs locally)  
- **Web UI**: Streamlit  
- **Knowledge base**: JSON file(s) under `data/` directory (e.g., `constitution.json`)  
- **Folder structure**:
- law_explainer_ai_agent/
├── app.py # Streamlit app UI
├── agent.py # Agent logic (retrieval + LLM interaction)
├── data/ # Data folder: contains legal articles JSON
│ └── constitution.json
├── utils/ # Helpers (e.g., Ollama interface)
└── README.md # This file


## Getting Started  
### Prerequisites  
- Python 3.8+ installed  
- Ollama installed and a model pulled (e.g., `ollama pull llama3`)  
- Required Python packages: `streamlit` (and any additional ones you use like `ollama-python` if applicable)  

### Installation  
1. Clone the repository:
  > git clone https://github.com/saqeeb05n/law_explainer_ai_agent.git
  > cd law_explainer_ai_agent


2. Install Python dependencies:
  > pip install streamlit


3. Ensure you have pulled an Ollama model:
  > ollama pull llama3

## Running the App
  > streamlit run app.py
