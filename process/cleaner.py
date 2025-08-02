import re

def clean_text(text):
    # Remove headers/footers/page numbers (simple heuristics)
    lines = text.split('\n')
    cleaned_lines = []
    for line in lines:
        # Remove lines that are just numbers or copyright
        if re.match(r'^\s*\d+\s*$', line): continue
        if re.search(r'copyright|all rights reserved', line, re.I): continue
        cleaned_lines.append(line)
    text = '\n'.join(cleaned_lines)
    # Normalize spaces, punctuation, encoding
    text = re.sub(r'\s+', ' ', text)
    text = text.replace('\u2013', '-')  # en-dash
    text = text.replace('\u2014', '-')  # em-dash
    text = text.replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u2018', "'").replace('\u2019', "'")
    text = text.strip()
    return text