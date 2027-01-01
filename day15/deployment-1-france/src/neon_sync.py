"""Optional Neon sync stub. Not required for tests."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from score import load_rows, summarize

def main():
    result = summarize(load_rows())
    print("would seed Neon run row:", result["n"], "rows,", result["counts"])

if __name__ == "__main__":
    main()
