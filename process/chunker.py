import re
from langdetect import detect

def split_into_paragraphs(text):
    # Split on double newlines or indented lines
    paras = re.split(r'\n\s*\n', text)
    return [p.strip() for p in paras if len(p.strip()) > 0]

def detect_qa_pairs(text):
    # Simple Q: ... A: ... detection
    qa_pairs = []
    pattern = re.compile(r'(Q[:：].+?)(A[:：].+?)(?=Q[:：]|$)', re.DOTALL | re.IGNORECASE)
    for match in pattern.finditer(text):
        q = match.group(1).replace('\n', ' ').strip()
        a = match.group(2).replace('\n', ' ').strip()
        qa_pairs.append((q, a))
    return qa_pairs

def chunk_text(text, detect_qa=False, language=None):
    # Optionally filter by language
    if language:
        try:
            if detect(text) != language:
                return []
        except Exception:
            return []
    if detect_qa:
        qa_pairs = detect_qa_pairs(text)
        if qa_pairs:
            return [{"input": q, "output": a} for q, a in qa_pairs]
    # Fallback: paragraph → summary/explanation
    paras = split_into_paragraphs(text)
    return [{"input": para, "output": ""} for para in paras if len(para.split()) > 5]