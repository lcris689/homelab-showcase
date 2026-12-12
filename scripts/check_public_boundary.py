from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCANNED_SUFFIXES = {".html", ".css", ".md", ".svg", ".js", ".json", ".yml", ".yaml"}
EXCLUDED = {Path(__file__).resolve(), ROOT / "SECURITY.md"}
RULES = {
    "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "loopback or operational URL": re.compile(r"(?:localhost|https?://(?:127\.|10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.))", re.I),
    "private host label": re.compile(r"\b(?:pve\d+|docker\d+)\b", re.I),
    "credential-like assignment": re.compile(r"\b(?:password|passwd|token|secret|api[_-]?key)\s*[:=]\s*(?!read\b|write\b|none\b)[^\s<]+", re.I),
    "private key material": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "SSH destination": re.compile(r"\bssh\s+(?:-\S+\s+)*[\w.-]+", re.I),
}


def iter_public_files():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.resolve() in EXCLUDED:
            continue
        if ".git" in path.parts or path.suffix.lower() not in SCANNED_SUFFIXES:
            continue
        yield path


def main() -> int:
    findings: list[str] = []
    for path in iter_public_files():
        text = path.read_text(encoding="utf-8")
        for label, pattern in RULES.items():
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append(f"{path.relative_to(ROOT)}:{line}: {label}")
    if findings:
        print("Public-boundary check failed:")
        print("\n".join(f"- {finding}" for finding in findings))
        return 1
    print("Public-boundary check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
