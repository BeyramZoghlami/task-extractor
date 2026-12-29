import httpx


def ping_ollama(prompt: str, model: str = "qwen2.5:1.5b") -> str:
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }
    with httpx.Client(timeout=30.0) as Client:
        response = Client.post("http://localhost:11434/api/chat", json=payload)
        response.raise_for_status()
    data = response.json()
    return data["message"]["content"]


if __name__ == "__main__":
    print(ping_ollama("say hi in 3 words."))
