#!/usr/bin/env python3
"""Verify a downloaded Markdown against a DeepWiki WebMCP export response.

Usage: python3 verify_export.py downloaded.md export-response.json [--raw-full]
The JSON may be an output object, CLI wrapper, or first object followed by diagnostics.
No network calls, file modifications, or browser access.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def load_output(path):
    obj, _end = json.JSONDecoder().raw_decode(path.read_text(encoding="utf-8-sig").lstrip())
    if not isinstance(obj, dict):
        raise ValueError("Export response must be an object")
    if "status" in obj:
        if obj["status"] != "Completed" or obj.get("error"):
            raise ValueError(f"Export did not complete successfully: {obj.get('status')}")
        obj = obj.get("output")
    if isinstance(obj, str):
        obj = json.loads(obj)
    if not isinstance(obj, dict):
        raise ValueError("Missing structured output")
    return obj


def verify(file, output, raw_full):
    data = file.read_bytes()
    if not data:
        raise ValueError("File is empty")
    text = data.decode("utf-8")
    if not text.strip():
        raise ValueError("File contains only whitespace")
    if output.get("downloadRequested") is not True:
        raise ValueError("Response does not indicate a requested download")
    size = output.get("bytes")
    if type(size) is not int or size <= 0 or len(data) != size:
        raise ValueError(f"File bytes {len(data)} do not match output.bytes={size!r}")
    verification = output.get("verification")
    coverage = False
    if verification is not None:
        if not isinstance(verification, dict):
            raise ValueError("Invalid verification object")
        expected = verification.get("expected")
        coverage = (
            type(expected) is int and expected > 0
            and verification.get("matched") == expected
            and verification.get("complete") is True
            and verification.get("missing") == []
        )
        if not coverage:
            raise ValueError("WebMCP did not verify full outline coverage")
    if raw_full:
        if not coverage:
            raise ValueError("Raw full export requires verified outline coverage")
        raw_size = verification.get("bytes")
        if type(raw_size) is not int or len(data) != raw_size:
            raise ValueError(f"Raw Markdown bytes {len(data)} do not match verification.bytes={raw_size!r}")
        mermaid = len(re.findall(r"^```mermaid\s*$", text, re.MULTILINE))
        if type(verification.get("mermaidBlocks")) is int and mermaid != verification["mermaidBlocks"]:
            raise ValueError(f"Mermaid block count {mermaid} differs from WebMCP result")
    return {
        "file": str(file.resolve()),
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "fileVerified": True,
        "rawFull": raw_full,
        "reportedOutlineCoverageVerified": coverage,
        "recordId": output.get("id"),
        "indexedCommit": output.get("indexedCommit"),
        "requestedFilename": output.get("filename"),
        "verification": verification,
        "note": "Checks UTF-8, non-empty file and response byte counts; full coverage is the tool's reported verification. Does not independently prove source truth or file freshness.",
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("markdown", type=Path)
    p.add_argument("response", type=Path)
    p.add_argument("--raw-full", action="store_true", help="Require complete full-Wiki verification and exact raw byte count")
    a = p.parse_args()
    try:
        print(json.dumps(verify(a.markdown, load_output(a.response), a.raw_full), ensure_ascii=False, indent=2))
    except (OSError, UnicodeError, ValueError, TypeError) as e:
        print(f"Verification failed: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
