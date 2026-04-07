import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def review_code(code):

    prompt = f"""
You are a senior software engineer.

Review this code:
{code}

Give:
1. Issues
2. Fixed code
3. Explanation
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]