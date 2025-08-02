import requests
import time

OLLAMA_API_URL = "http://localhost:11434/api/generate"

def query_ollama(prompt: str, model: str = "deepseek-r1:1.5b", max_retries: int = 3, sleep_time: float = 1.0) -> str:
    """
    Query the Ollama API with a prompt and return the model's response as a string.
    Handles errors, timeouts, and retries.
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    for attempt in range(max_retries):
        try:
            response = requests.post(OLLAMA_API_URL, json=payload, timeout=30)
            response.raise_for_status()
            data = response.json()
            if "response" in data:
                return data["response"].strip()
            else:
                raise ValueError(f"Malformed Ollama response: {data}")
        except (requests.RequestException, ValueError) as e:
            if attempt < max_retries - 1:
                time.sleep(sleep_time)
            else:
                raise RuntimeError(f"Ollama API error after {max_retries} attempts: {e}")

def rewrite_input_for_clarity(text, model="deepseek-r1:1.5b"):
    prompt = (
        "Rewrite the following text to be a clear, concise question or instruction for an AI model:\n\n"
        f"{text}\n"
    )
    return query_ollama(prompt, model=model)

def generate_synthetic_output(input_text, model="deepseek-r1:1.5b"):
    prompt = (
        "Given the following input, generate a high-quality answer or completion as if for an AI training dataset:\n\n"
        f"{input_text}\n"
    )
    return query_ollama(prompt, model=model)