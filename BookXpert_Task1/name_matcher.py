#!/usr/bin/env python3
"""
name_matcher.py

Usage:
  # fallback mode (no extra installs)
  python name_matcher.py --mode fallback --query "Geetha"

  # interactive fallback (CLI prompt)
  python name_matcher.py --mode fallback --interactive

  # embedding mode (requires sentence-transformers)
  pip install sentence-transformers numpy scipy
  python name_matcher.py --mode embed --query "Egg"

Description:
  - Mode "fallback": uses difflib.SequenceMatcher (character-level similarity).
  - Mode "embed": uses sentence-transformers/paraphrase-MiniLM-L6-v2 to compute
    embeddings + cosine similarity for semantic matching.
"""

import argparse
import sys
from difflib import SequenceMatcher
from pprint import pprint

# --- Default candidate names (30+ names) ---
DEFAULT_NAMES = [
    "Geetha", "Geeta", "Gita", "Githaa", "Geetika", "Gitu", "Githa", "Githa Devi", "Gita Devi",
    "Girish", "Girish Kumar", "Sita", "Seeta", "Leela", "Lila", "Latha", "Latha Devi", "Ramesh",
    "Ramesh Kumar", "Ram", "Rama", "Ramya", "Ramya Devi", "Kiran", "Kirana", "Kiran Kumar",
    "Kavya", "Kavitha", "Kavitha Reddy", "Kavya Reddy", "Anita", "Anitha", "Anitha Devi", "Anu", "Anusha"
]

# ----------------------------
# Fallback similarity methods
# ----------------------------
def similarity_score_seq(a: str, b: str) -> float:
    """Character-level similarity [0,1] using difflib.SequenceMatcher."""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def get_matches_fallback(query: str, candidates: list, top_k: int = 10):
    """Return best match and top_k matches using fallback string similarity."""
    scores = []
    for name in candidates:
        score = similarity_score_seq(query, name)
        scores.append((name, float(score)))
    scores.sort(key=lambda x: x[1], reverse=True)
    best = scores[0] if scores else (None, 0.0)
    return best, scores[:top_k]

# ----------------------------
# Embedding-based methods
# ----------------------------
def try_import_sentence_transformers():
    """Try to import sentence_transformers; return model class or raise informative error."""
    try:
        from sentence_transformers import SentenceTransformer
        return SentenceTransformer
    except Exception as e:
        raise ImportError(
            "Embedding mode requires 'sentence-transformers'.\n"
            "Install with: pip install sentence-transformers numpy scipy\n"
            f"Original error: {e}"
        )

def embed_list(model, items):
    """Return numpy embeddings for a list of strings using a SentenceTransformer model instance."""
    # convert_to_numpy=True means it returns numpy arrays (fast to compute cosine)
    return model.encode(items, convert_to_numpy=True, show_progress_bar=False)

def cosine_sim(a, b):
    """Cosine similarity between two numpy vectors."""
    import numpy as np
    an = a / (np.linalg.norm(a) + 1e-12)
    bn = b / (np.linalg.norm(b) + 1e-12)
    return float(np.dot(an, bn))

def get_matches_embeddings(query: str, candidates: list, model_name: str = "paraphrase-MiniLM-L6-v2", top_k: int = 10):
    """
    Compute embeddings (on-the-fly) and return best match and top_k list.
    Note: For small candidate lists (30 names) on CPU this is fast.
    """
    SentenceTransformer = try_import_sentence_transformers()
    model = SentenceTransformer(model_name)
    candidate_embs = embed_list(model, candidates)
    q_emb = model.encode([query], convert_to_numpy=True)[0]
    scores = []
    for name, emb in zip(candidates, candidate_embs):
        sc = cosine_sim(q_emb, emb)
        scores.append((name, sc))
    scores.sort(key=lambda x: x[1], reverse=True)
    best = scores[0] if scores else (None, 0.0)
    return best, scores[:top_k]

# ----------------------------
# CLI and interactive handling
# ----------------------------
def print_matches(best, top_matches):
    print(f"\nBest match: {best[0]}  —  similarity: {best[1]:.4f}\n")
    print("Top matches:")
    for i, (nm, sc) in enumerate(top_matches, start=1):
        print(f"  {i}. {nm} — {sc:.4f}")
    print()

def main(argv):
    parser = argparse.ArgumentParser(description="Name matching CLI (fallback or embedding modes).")
    parser.add_argument("--mode", choices=["fallback", "embed"], default="fallback", help="Mode to run")
    parser.add_argument("--query", type=str, help="Query name to match")
    parser.add_argument("--topk", type=int, default=10, help="Number of top matches to show")
    parser.add_argument("--interactive", action="store_true", help="Run interactive prompt")
    parser.add_argument("--model", type=str, default="paraphrase-MiniLM-L6-v2", help="sentence-transformers model name for embed mode")
    parser.add_argument("--names-file", type=str, help="Optional newline-delimited file with candidate names (overrides default list)")
    args = parser.parse_args(argv)

    # Load candidate names
    candidates = DEFAULT_NAMES.copy()
    if args.names_file:
        try:
            with open(args.names_file, "r", encoding="utf-8") as f:
                file_names = [ln.strip() for ln in f if ln.strip()]
                if file_names:
                    candidates = file_names
        except Exception as e:
            print(f"Warning: Failed to read names file: {e}. Using default list.")

    def handle_query(q):
        if args.mode == "fallback":
            best, top = get_matches_fallback(q, candidates, top_k=args.topk)
        else:
            try:
                best, top = get_matches_embeddings(q, candidates, model_name=args.model, top_k=args.topk)
            except ImportError as e:
                print(e)
                return
        print_matches(best, top)

    # Interactive or single query
    if args.interactive:
        print("Interactive mode (type 'exit' or Ctrl+C to quit). Using mode:", args.mode)
        try:
            while True:
                q = input("Enter name> ").strip()
                if not q:
                    continue
                if q.lower() in ("exit", "quit"):
                    break
                handle_query(q)
        except KeyboardInterrupt:
            print("\nBye!")
    else:
        if not args.query:
            print("Error: --query is required in non-interactive mode. Use --interactive for prompt mode.")
            parser.print_help()
            return
        handle_query(args.query)

if __name__ == "__main__":
    main(sys.argv[1:])
