#!/usr/bin/env python3
"""Offline catalog-specific integrity checks; Linkguard validates Markdown links."""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MARKDOWN = ("README.md", "CLIENTS.md", "COMPATIBILITY.md", "TROUBLESHOOTING.md", "CONTRIBUTING.md")
ENTRY = re.compile(r"^- \*\*\[([^\]]+)\]\(([^\s)]+)\)\*\*")
TABLES = {
    "CLIENTS.md": {
        "Windows, macOS & Linux (desktop)": 4,
        "Android and Android TV": 4,
        "iOS, iPadOS, macOS, Apple TV": 4,
        "Routers, headless Linux and rooted Android": 4,
    },
    "COMPATIBILITY.md": {
        "User-facing clients": 5,
        "Server management": 4,
        "Router and subscription integrations": 4,
        "Tunneling and camouflage compatibility": 3,
        "Allowlist transport compatibility": 4,
        "Protocol and transport vocabulary": 3,
    },
}


def primary_url(url: str) -> str:
    """Normalize equivalent GitHub references, preserving distinct nested paths."""
    uri = urlsplit(url)
    path = uri.path.rstrip("/")
    parts = path.strip("/").split("/")
    if uri.hostname and uri.hostname.lower() in {"github.com", "www.github.com"} and len(parts) >= 2:
        parts[0] = parts[0].lower()
        parts[1] = parts[1].lower().removesuffix(".git")
        return uri._replace(scheme="https", netloc="github.com", path="/" + "/".join(parts), fragment="").geturl()
    return uri._replace(netloc=uri.netloc.lower(), path=path).geturl()


def check_readme(contents: str) -> tuple[list[str], list[str], int]:
    problems, warnings = [], []
    if not re.search(r'^<h1 align="center">Awesome VPN</h1>$', contents, re.MULTILINE):
        problems.append("README.md: expected top-level title")
    section = ""
    sections = Counter()
    entries = []
    github_count = 0
    for line_no, line in enumerate(contents.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:]
            sections[section] += 1
        if not line.startswith("- **["):
            continue
        found = ENTRY.match(line)
        if not found:
            problems.append(f"README.md:{line_no}: malformed primary catalog entry")
            continue
        name, url = found.groups()
        try:
            uri = urlsplit(url)
            if uri.scheme not in {"http", "https"} or not uri.hostname or "\\" in url or not name.strip():
                raise ValueError("invalid primary URL")
            normalized = primary_url(url)
        except ValueError:
            problems.append(f"README.md:{line_no}: invalid primary URL: {url}")
            continue
        if uri.scheme != "https":
            warnings.append(f"README.md:{line_no}: non-HTTPS primary URL: {url}")
        if uri.hostname.lower() in {"github.com", "www.github.com"}:
            github_count += 1
        # The maintenance section contains explanatory references, not catalog resources.
        if section == "Maintenance and contributing":
            continue
        if not section or section == "Contents" or not line[found.end():].strip():
            problems.append(f"README.md:{line_no}: expected a catalog section and description")
        entries.append((section, normalized))
    for section, count in sections.items():
        if count > 1:
            problems.append(f"README.md: repeated top-level section: {section}")
    for required in ("Contents", "Maintenance and contributing"):
        if required not in sections:
            problems.append(f"README.md: missing required section: {required}")
    for (sect, url), count in Counter(entries).items():
        if count > 1:
            problems.append(f"Duplicate primary entry in same section: {sect}: {url}")
    repeated_across = sum(count > 1 for count in Counter(url for _, url in entries).values())
    if repeated_across:
        warnings.append(f"{repeated_across} projects appear in multiple topical sections; review intentional repeats")
    if not entries:
        problems.append("README.md: no catalog entries")
    return problems, warnings, github_count


def check_tables(filename: str, content: str) -> tuple[list[str], int]:
    """Validate the fixed schemas of the client and compatibility matrices."""
    expected = TABLES[filename]
    problems = []
    section = ""
    row_counts = Counter()
    seen = set()
    for line_no, line in enumerate(content.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:]
            continue
        if not line.startswith("|"):
            continue
        if section not in expected:
            problems.append(f"{filename}:{line_no}: unexpected table outside a known matrix section")
            continue
        cells = re.split(r"(?<!\\)\|", line)
        if cells[0] or cells[-1].strip() or len(cells) != expected[section] + 2:
            problems.append(f"{filename}:{line_no}: expected {expected[section]} table columns")
            continue
        cells = [cell.strip() for cell in cells[1:-1]]
        if not all(cells):
            problems.append(f"{filename}:{line_no}: empty table cell")
        if section not in seen:
            seen.add(section)
            continue  # header
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue  # separator
        row_counts[section] += 1
        if section != "Protocol and transport vocabulary" and "](" not in line:
            problems.append(f"{filename}:{line_no}: missing project link")
    for section in expected:
        if not row_counts[section]:
            problems.append(f"{filename}: missing or empty matrix: {section}")
    if filename == "CLIENTS.md" and sum(row_counts.values()) < 10:
        problems.append("CLIENTS.md: suspiciously short client directory")
    return problems, sum(row_counts.values())


def check_catalog(root: Path) -> tuple[list[str], list[str], dict[str, int]]:
    problems, warnings, counts = [], [], {}
    for name in MARKDOWN:
        path = root / name
        if not path.is_file():
            problems.append(f"Missing required file: {name}")
            continue
        if name == "README.md":
            errors, notices, count = check_readme(path.read_text(encoding="utf-8"))
            problems.extend(errors)
            warnings.extend(notices)
            counts["GitHub entries"] = count
        elif name in TABLES:
            errors, count = check_tables(name, path.read_text(encoding="utf-8"))
            problems.extend(errors)
            counts[name + " rows"] = count
    return problems, warnings, counts


def validate() -> int:
    problems, warnings, counts = check_catalog(ROOT)
    print("Catalog check: " + "; ".join(f"{count} {label}" for label, count in counts.items()))
    for notice in warnings:
        print(f"[WARN] {notice}")
    for problem in problems:
        print(f"[FAIL] {problem}")
    if problems:
        print(f"FAIL: {len(problems)} catalog integrity error(s)")
        return 1
    print("PASS: catalog structure, primary entries, duplicate checks and matrix schemas")
    return 0


if __name__ == "__main__":
    sys.exit(validate())
