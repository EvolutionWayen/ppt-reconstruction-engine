"""CLI for the PPTX compiler MVP."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .compiler import compile_document


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--asset-root", type=Path, default=Path("."))
    parser.add_argument("--width", type=float, default=13.333333)
    parser.add_argument("--height", type=float, default=7.5)
    args = parser.parse_args()
    document = json.loads(args.document.read_text(encoding="utf-8"))
    result = compile_document(document, args.output, args.width, args.height, args.asset_root)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
