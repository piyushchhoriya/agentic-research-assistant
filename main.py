"""
Entry point for the CrewAI Research-Assistant project.

Usage:
    python main.py --question "Your research question here"
"""

# ── 1. Load credentials early ──────────────────────────────────────────────────
from dotenv import load_dotenv; load_dotenv()

import argparse
import os
from agents.controller import make_controller
from memory.vector_store import ensure_vector_store

# Optional safety check: fail fast if keys are missing
REQUIRED_VARS = ("OPENAI_API_KEY", "TAVILY_API_KEY", "PINECONE_API_KEY",
                 "PINECONE_ENVIRONMENT")
missing = [v for v in REQUIRED_VARS if not os.getenv(v)]
if missing:
    raise RuntimeError(f"Missing env variables: {', '.join(missing)}. "
                       "Add them to .env and reload.")

# ── 2. CLI parsing helper ──────────────────────────────────────────────────────
def cli() -> str:
    parser = argparse.ArgumentParser(
        description="Ask a research question and receive a verified summary."
    )
    parser.add_argument("--question", "-q", required=True, help="Research query")
    return parser.parse_args().question

# ── 3. Main orchestration ──────────────────────────────────────────────────────
def main() -> None:
    question = cli()

    # Make sure the Pinecone index exists (first run creates it)
    ensure_vector_store()

    controller = make_controller()
    answer = controller.handle_query(question)

    print("\n─" * 40)
    print("FINAL ANSWER\n")
    print(answer)
    print("\n─" * 40)

# ── 4. Script guard ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
