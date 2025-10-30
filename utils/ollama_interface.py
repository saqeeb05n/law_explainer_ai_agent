import subprocess

def ollama_query(prompt, model="llama3"):
    try:
        # Run the Ollama model with a simple prompt
        cmd = ["ollama", "run", model]
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        out, err = process.communicate(prompt)
        
        if process.returncode != 0:
            print("Ollama error:", err)
            return "Error running Ollama model. Please check if Ollama is running and the model is installed."
        
        return out.strip()
    
    except Exception as e:
        return f"Exception occurred: {e}"
