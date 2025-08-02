# PDF Hunters

Extract, clean, and structure data from PDFs for AI fine-tuning.

## Usage

```bash
python pdf_hunters.py --input "C:/Users/LENOVO/Downloads/The Ultimate Python Handbook.pdf" --output full_data.jsonl --extract-qa-with-llm --rewrite-inputs --generate-synthetic-output --enhance-with deepseek
```

## Features

- Fast PDF text extraction (PyMuPDF)
- Cleans and normalizes text
- Detects Q&A pairs or chunks by paragraph
- Optionally enhances each chunk using a local DeepSeek model via Ollama (`--enhance-with deepseek`)
- **LLM-powered Q&A extraction** from any text (`--extract-qa-with-llm`)
- **LLM-powered input rewriting** for clarity (`--rewrite-inputs`)
- **LLM-powered synthetic output generation** for missing outputs (`--generate-synthetic-output`)
- Exports to JSONL for AI training
- Progress bar, logging, and stats

## Extending

- Add OCR, advanced chunking, or language models as needed.