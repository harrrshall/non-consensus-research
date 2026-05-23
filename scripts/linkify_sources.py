#!/usr/bin/env python3
"""
linkify_sources.py — convert plain-text Source Index titles to Markdown links.

For every sector's research.md under ./research/<sector>/research.md, finds rows
in '## Source Index' tables whose Title cell is plain text, and wraps them as
[Title](URL) using URLs from that sector's sources.json (or any URL in the row).

Usage:
    python3 scripts/linkify_sources.py
    python3 scripts/linkify_sources.py --research-dir path/to/research

Auto-discovers sectors from the filesystem. Idempotent. Safe to re-run.
"""

import argparse
import difflib
import json
import re
from pathlib import Path

URL_PATTERN = re.compile(r"https?://[^\s)|<>]+")


def load_sources_map(sector_dir: Path):
    j = sector_dir / "sources.json"
    if not j.exists():
        return []
    try:
        data = json.loads(j.read_text(encoding="utf-8"))
    except Exception:
        return []
    items = data if isinstance(data, list) else data.get("sources", [])
    out = []
    for it in items:
        title = str(it.get("title", "")).strip()
        url = str(it.get("url", "")).strip()
        if title and url.startswith(("http://", "https://")):
            out.append((title.lower(), url))
    return out


def split_cells(row: str):
    s = row.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def is_table_separator(line: str) -> bool:
    if "|" not in line:
        return False
    parts = [p.strip() for p in line.strip().strip("|").split("|")]
    return all(re.match(r"^:?-{3,}:?$", p) for p in parts if p)


def is_table_row(line: str) -> bool:
    s = line.strip()
    return s.startswith("|") and s.count("|") >= 2 and not is_table_separator(line)


def is_already_link(title: str) -> bool:
    s = title.strip()
    return s.startswith("[") and "](" in s


def find_col(headers, *keywords):
    for i, h in enumerate(headers):
        hl = h.lower()
        for kw in keywords:
            if kw in hl:
                return i
    return -1


def linkify(md_path: Path, sources_list):
    text = md_path.read_text(encoding="utf-8")
    lines = text.split("\n")

    # Find Source Index section bounds
    si_start = None
    si_end = len(lines)
    for i, line in enumerate(lines):
        s = line.strip().lower()
        if si_start is None and re.match(r"^#{2,3}\s*source\s*index", s):
            si_start = i
        elif si_start is not None and re.match(r"^##\s+", line) and i > si_start:
            si_end = i
            break
    if si_start is None:
        return 0

    titles_lower = [t for (t, _) in sources_list]
    title_to_url = {t: url for (t, url) in sources_list}

    changed = 0
    i = si_start + 1
    while i < si_end:
        line = lines[i]
        if not is_table_row(line):
            i += 1
            continue
        if i + 1 >= si_end or not is_table_separator(lines[i + 1]):
            i += 1
            continue
        headers = split_cells(line)
        title_col = find_col(headers, "title", "source", "name")
        url_col = find_col(headers, "url", "link")
        if title_col == -1:
            i += 2
            while i < si_end and is_table_row(lines[i]):
                i += 1
            continue

        j = i + 2
        while j < si_end and is_table_row(lines[j]):
            cells = split_cells(lines[j])
            if title_col < len(cells):
                title = cells[title_col]
                if title and not is_already_link(title):
                    url = ""
                    if url_col != -1 and url_col < len(cells):
                        m = URL_PATTERN.search(cells[url_col].strip())
                        if m:
                            url = m.group(0).rstrip(".,);")
                    if not url:
                        for c in cells:
                            m = URL_PATTERN.search(c)
                            if m:
                                url = m.group(0).rstrip(".,);")
                                break
                    if not url and titles_lower:
                        match = difflib.get_close_matches(
                            title.lower(), titles_lower, n=1, cutoff=0.55
                        )
                        if match:
                            url = title_to_url.get(match[0], "")
                    if url:
                        safe = title.replace("]", "\\]")
                        cells[title_col] = f"[{safe}]({url})"
                        lines[j] = "| " + " | ".join(cells) + " |"
                        changed += 1
            j += 1
        i = j

    if changed:
        md_path.write_text("\n".join(lines), encoding="utf-8")
    return changed


def discover_sectors(research_dir: Path):
    if not research_dir.exists():
        return []
    out = []
    for child in sorted(research_dir.iterdir()):
        if child.is_dir() and (child / "research.md").exists():
            out.append(child)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--research-dir",
        default="research",
        help="Path to the research/ directory (default: ./research)",
    )
    args = ap.parse_args()

    research_dir = Path(args.research_dir)
    sectors = discover_sectors(research_dir)
    if not sectors:
        print(f"No sectors with research.md found under {research_dir.resolve()}")
        return

    total = 0
    for sector_dir in sectors:
        sources = load_sources_map(sector_dir)
        n = linkify(sector_dir / "research.md", sources)
        total += n
        print(f"  {sector_dir.name}: {n} titles linkified (sources={len(sources)})")
    print(f"\nGrand total: {total} rows linkified")


if __name__ == "__main__":
    main()
