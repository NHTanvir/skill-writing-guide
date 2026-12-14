#!/usr/bin/env python3
"""Print the text of a PDF. Exit 0 on success, 1 on a read error, 2 on bad usage or no text layer."""

import subprocess
import sys

if len(sys.argv) != 2:
    print("usage: extract_text.py <file.pdf>", file=sys.stderr)
    sys.exit(2)
try:
    result = subprocess.run(["pdftotext", "-layout", sys.argv[1], "-"], capture_output=True, text=True, check=True)
except FileNotFoundError:
    print("error: pdftotext is not installed; install poppler-utils", file=sys.stderr)
    sys.exit(1)
except subprocess.CalledProcessError as exc:
    print(f"error: could not read {sys.argv[1]}: {exc.stderr.strip()}", file=sys.stderr)
    sys.exit(1)
if not result.stdout.strip():
    print("error: the PDF has no text layer (it may be a scan)", file=sys.stderr)
    sys.exit(2)
print(result.stdout)
