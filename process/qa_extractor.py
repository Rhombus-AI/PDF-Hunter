from utils.ollama_utils import query_ollama

def extract_qa_pairs_with_llm(text, model="deepseek-r1:1.5b", logger=None):
    """
    Use a local LLM to extract Q&A pairs from arbitrary text.
    Returns a list of {"input": ..., "output": ...} dicts.
    """
    prompt = (
        "Extract all possible question-answer pairs from the following text. "
        "Return a JSON array of objects, each with 'input' (the question) and 'output' (the answer):\n\n"
        f"{text}\n"
    )
    try:
        response = query_ollama(prompt, model=model)
        import json, re
        match = re.search(r'\[.*\]', response, re.DOTALL)
        if match:
            pairs = json.loads(match.group(0))
            if isinstance(pairs, list):
                return [p for p in pairs if "input" in p and "output" in p]
        match = re.search(r'\{.*\}', response, re.DOTALL)
        if match:
            pair = json.loads(match.group(0))
            if "input" in pair and "output" in pair:
                return [pair]
        if logger:
            logger.warning(f"Malformed LLM Q&A extraction response: {response}")
    except Exception as e:
        if logger:
            logger.error(f"Q&A extraction failed: {e}")
    return []