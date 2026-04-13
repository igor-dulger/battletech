#!/usr/bin/env python3
"""
Cleanup script for BattleTech knowledge base.
Removes:
1. Navigation tables (the huge "| Battlemechs |" table at end of files)
2. Base64 inline images (replaces with plain text label)
3. External wiki image lines (https://static.wikia.nocookie.net/...)
"""

import re
import os
import glob

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

# Matches: ![AltText](data:image/...base64,...) Some Text
# Keeps "Some Text" part after the image
RE_BASE64_IMG_INLINE = re.compile(
    r'!\[[^\]]*\]\(data:image/[^)]+\)\s*'
)

# Matches any inline wiki/external image: ![Alt](https://...)
# Keeps any text that follows on the same line
RE_EXTERNAL_IMG_INLINE = re.compile(
    r'!\[[^\]]*\]\(https://[^)]+\)\s*'
)


def remove_nav_table(lines: list[str]) -> list[str]:
    """Remove the trailing Battlemechs navigation table (last 2-3 lines)."""
    # The nav table is always the last 2-3 lines and looks like:
    # |  |  |  |  | ... (many empty cells - header)
    # | --- | --- | ... (separator)
    # | | Battlemechs | ... (content)
    # Find where it starts (look backwards for the "| Battlemechs |" line
    # and the preceding separator/header lines)
    NAV_MARKERS = ('| Battlemechs |', '| MechWarriors |')
    for i in range(len(lines) - 1, -1, -1):
        if any(marker in lines[i] for marker in NAV_MARKERS):
            # Go back to find the start of this table block (header + sep)
            start = i
            while start > 0 and lines[start - 1].strip().startswith('|'):
                start -= 1
            # Also remove trailing blank lines before the table
            while start > 0 and lines[start - 1].strip() == '':
                start -= 1
            return lines[:start]
    return lines


def clean_file(path: str) -> tuple[int, int]:
    """Clean a single file. Returns (original_lines, new_lines)."""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    original_lines = content.count('\n')

    lines = content.splitlines(keepends=True)

    # 1. Remove nav table
    lines = remove_nav_table(lines)

    # 2. Process each line
    cleaned = []
    for line in lines:
        # Replace base64 inline images with just the following text
        line = RE_BASE64_IMG_INLINE.sub('', line)

        # Replace external wiki images with just the following text (or remove if nothing follows)
        line = RE_EXTERNAL_IMG_INLINE.sub('', line)

        # Skip lines that became empty after base64 removal (were only an image)
        if line.strip() == '':
            # Keep blank lines for formatting, but collapse runs of 3+ blank lines
            cleaned.append('\n')
            continue

        cleaned.append(line)

    # Collapse runs of more than 2 consecutive blank lines into 2
    result_lines = []
    blank_count = 0
    for line in cleaned:
        if line.strip() == '':
            blank_count += 1
            if blank_count <= 2:
                result_lines.append(line)
        else:
            blank_count = 0
            result_lines.append(line)

    new_content = ''.join(result_lines).rstrip() + '\n'
    new_lines = new_content.count('\n')

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)

    return original_lines, new_lines


def main():
    md_files = glob.glob(os.path.join(OUTPUT_DIR, "**", "*.md"), recursive=True)
    md_files.sort()

    total_before = 0
    total_after = 0
    modified = 0

    for path in md_files:
        before, after = clean_file(path)
        total_before += before
        total_after += after
        if before != after:
            modified += 1
            rel = os.path.relpath(path, OUTPUT_DIR)
            print(f"  {rel}: {before} → {after} lines (-{before - after})")

    print(f"\nDone: {modified}/{len(md_files)} files modified")
    print(f"Total lines: {total_before} → {total_after} (-{total_before - total_after})")


if __name__ == "__main__":
    main()
