"""
13_clean_release.py

Prepares the public JSONL release from the exported enriched index.

What it does:
  1. Reads repositories_enriched_new.json line by line (one record per line)
  2. Sets metadata to null when it holds a GitHub API error response
     (e.g. rate-limit messages) instead of repository metadata
  3. Writes the cleaned records to a new JSONL file

Usage:
  python 13_clean_release.py
"""

import json
from pathlib import Path

INPUT_PATH = Path("../data/repositories_enriched_new.json")
OUTPUT_PATH = Path("../data/RepoSnipyData.jsonl")


def is_api_error(metadata) -> bool:
    return isinstance(metadata, dict) and "message" in metadata and "full_name" not in metadata


def main():
    total = 0
    cleaned = 0

    with open(INPUT_PATH) as fin, open(OUTPUT_PATH, "w") as fout:
        for line in fin:
            if not line.strip():
                continue
            record = json.loads(line)
            total += 1

            if is_api_error(record.get("metadata")):
                record["metadata"] = None
                cleaned += 1

            fout.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Records : {total}")
    print(f"Metadata set to null: {cleaned}")
    print(f"Saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
