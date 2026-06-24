import ollama
import requests
import json
import dotenv
import os   

dotenv.load_dotenv()

OLLAMA_API_KEY=os.getenv("OLLAMA_API_KEY")
base_url = "https://ollama.com/api/web_search"

response = requests.post(base_url, json={"query": "What is Ollama?"}, headers={"Authorization": f"Bearer {OLLAMA_API_KEY}"})
print(response.json()   )

