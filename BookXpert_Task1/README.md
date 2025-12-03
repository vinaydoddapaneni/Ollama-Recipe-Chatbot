# Name Matcher (Task 1) — BookXpert assignment

This project implements Task 1: a name matching system that returns the best matching name and a ranked list with similarity scores.

Files:
- name_matcher.py : main script (CLI)
- demo_queries.txt : (optional) sample queries

## Quick start — fallback mode (no external installs)
Run (Linux / Windows PowerShell):
    python name_matcher.py --mode fallback --query "Geetha"

Example:
    python name_matcher.py --mode fallback --query "Gita"

## Optional — embedding mode (recommended for better results)
Install dependencies:
    pip install sentence-transformers numpy scipy

Run:
    python name_matcher.py --mode embed --query "Geetha"

Notes:
- Default embedding model: `paraphrase-MiniLM-L6-v2` (small, CPU-friendly).
- To use a custom list of names:
    python name_matcher.py --mode fallback --query "Gita" --names-file my_names.txt
  where `my_names.txt` contains one name per line.

## Expected output format
- Best match with similarity score (0.0 - 1.0).
- Ranked list of top-k matches with scores.

