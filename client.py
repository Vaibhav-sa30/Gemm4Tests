import requests
import json
import os

class GemmaClient:
    """
    A flexible client to interact with Gemma 4 via Local Ollama (Dev)
    or Cloud APIs (Production/Audit).
    """
    def __init__(self, model: str = None, api_key: str = None, base_url: str = None):
        self.api_key = api_key or os.getenv("GEMMA_API_KEY")
        
        # Use provided URL or default to local Ollama
        self.base_url = base_url or os.getenv("GEMMA_API_URL", "http://localhost:11434/api/generate")
        
        # Default to gemma2:2b for local dev if not specified
        self.model = model or ("gemma4:e2b" if self.api_key else "gemma2:2b")

    def query(self, prompt: str) -> str:
        """
        Queries the configured backend (Local or Cloud).
        """
        if self.api_key:
            return self._query_cloud(prompt)
        return self._query_local(prompt)

    def _query_local(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(self.base_url, json=payload, timeout=300)
            response.raise_for_status()
            return response.json().get("response", "EMPTY RESPONSE")
        except Exception as e:
            return f"LOCAL ERROR: {e}"

    def _query_cloud(self, prompt: str) -> str:
        """
        Placeholder for Cloud API integration (e.g., Google AI Studio, OpenRouter, or Groq).
        """
        # This can be customized based on your preferred provider
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {"model": self.model, "messages": [{"role": "user", "content": prompt}]}
        
        try:
            response = requests.post(self.base_url, headers=headers, json=payload, timeout=600)
            response.raise_for_status()
            # Standard OpenAI-style response path
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"CLOUD ERROR: {e}"
