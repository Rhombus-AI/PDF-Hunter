import argparse
import os
from utils.logger import setup_logger
from utils.config import Config
from extract.pdf_loader import get_pdf_files, extract_text_from_pdf
from process.cleaner import clean_text
from process.chunker import chunk_text
from export.json_writer import write_jsonl
from tqdm import tqdm
from utils.ollama_utils import query_ollama
import json
import re
import regex

def extract_qa_pairs_from_paragraph(paragraph, model="deepseek-r1:1.5b", logger=None):
    prompt = (
        "Given the following text, generate 5 clear, concise question-answer pairs. "
        "Respond ONLY with a JSON array of objects, each with 'input' (the question) and 'output' (the answer). "
        "No explanations, no markdown, no tags, no <think>.\n\n"
        f"Text:\n{paragraph}\n"
    )
    try:
        response = query_ollama(prompt, model=model)
        # Remove markdown code blocks if present
        response = response.replace("```json", "").replace("```", "").strip()
        # Extract the first JSON array using regex (recursive)
        match = regex.search(r'\[(?:[^\[\]]|(?R))*\]', response, regex.DOTALL)
        if match:
            pairs = json.loads(match.group(0))
            # Filter out any pairs with <think> or empty input/output
            clean_pairs = [
                p for p in pairs
                if isinstance(p, dict)
                and "input" in p and "output" in p
                and p["input"].strip() and p["output"].strip()
                and "<think>" not in p["input"].lower()
                and "<think>" not in p["output"].lower()
            ]
            return clean_pairs
        if logger:
            logger.warning(f"Malformed model response: {response}")
    except Exception as e:
        if logger:
            logger.error(f"Q&A extraction failed: {e}")
    return []

def process_txt_file(txt_path, output_jsonl, model, logger=None):
    with open(txt_path, "r", encoding="utf-8") as f:
        text = f.read()
    paragraphs = [p.strip() for p in text.split('\n\n') if len(p.strip()) > 0]
    for idx, para in enumerate(tqdm(paragraphs, desc=f"Processing {os.path.basename(txt_path)} paragraphs")):
        try:
            pairs = extract_qa_pairs_from_paragraph(para, model=model, logger=logger)
            if pairs:
                write_jsonl(pairs, output_jsonl)
        except Exception as e:
            if logger:
                logger.error(f"Exception on paragraph {idx+1}: {e}")
            else:
                print(f"Exception on paragraph {idx+1}: {e}")

def main():
    parser = argparse.ArgumentParser(description="PDF Hunters: Extract and structure data from PDFs for AI fine-tuning.")
    parser.add_argument('--input', required=True, help='Input PDF file or folder')
    parser.add_argument('--output', required=True, help='Output JSONL file')
    parser.add_argument('--max-pages', type=int, default=None, help='Max pages per PDF')
    parser.add_argument('--min-words', type=int, default=10, help='Min words per page')
    parser.add_argument('--language', type=str, default=None, help='Language filter (e.g., en)')
    parser.add_argument('--model', type=str, default="deepseek-r1:1.5b", help='Local LLM model name for enhancement')
    args = parser.parse_args()

    config = Config(args)
    logger = setup_logger()
    pdf_files = get_pdf_files(config.input_path)
    logger.info(f"Found {len(pdf_files)} PDF(s)")

    txt_files = []
    # Step 1: Convert PDFs to .txt files
    for pdf_path in tqdm(pdf_files, desc="PDFs"):
        logger.info(f"Extracting text from {pdf_path}")
        pages = extract_text_from_pdf(pdf_path, config.max_pages, config.min_words, logger)
        cleaned_pages = [clean_text(page) for page in pages]
        txt_path = os.path.splitext(os.path.basename(pdf_path))[0] + ".txt"
        with open(txt_path, "w", encoding="utf-8") as f:
            for page in cleaned_pages:
                f.write(page + "\n\n")
        txt_files.append(txt_path)
        logger.info(f"Saved cleaned text to {txt_path}")

    # Step 2: Convert .txt files to dataset
    for txt_path in txt_files:
        process_txt_file(txt_path, config.output_path, config.model, logger=logger)
    logger.info(f"Done! Dataset saved to {config.output_path}")

if __name__ == "__main__":
    main()