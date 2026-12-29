#!/usr/bin/env python3
"""Report page count and how full each bullet line is in a resume PDF.

Usage: python3 line_fill.py resume.pdf

A line's fill is how far its text reaches toward the right margin
(0 = starts at the bullet text indent, 1 = touches the margin).
Only bullet lines and their continuation lines are checked.

Flags:
  - a bullet that runs to three or more lines
  - a multi-line bullet whose last line is less than 0.85 full
  - a last line that is more than 0.98 full, which Word may wrap

Needs pdftotext (poppler). No other packages.
"""
import html as htmllib
import re
import subprocess
import sys

# \uf0b7 and \uf0a7 are what Word's Symbol and Wingdings bullets become in a PDF.
BULLETS = ("●", "•", "▪", "■", "◦", "○", "‣", "·", "-", "–", "*", "\uf0b7", "\uf0a7")
SHORT, FULL, MAX_LINES = 0.85, 0.98, 2

WORD_RE = re.compile(
    r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>', re.S)


def read_pages(pdf):
    """Return one list of words per page. A word is (x0, y0, x1, y1, text)."""
    try:
        run = subprocess.run(["pdftotext", "-bbox-layout", pdf, "-"], capture_output=True)
    except FileNotFoundError:
        sys.exit("pdftotext was not found. Install poppler:\n"
                 "  macOS: brew install poppler\n"
                 "  Debian or Ubuntu: sudo apt install poppler-utils")
    if run.returncode:
        sys.exit(f"pdftotext could not read {pdf}: {run.stderr.decode(errors='replace').strip()}")
    doc = run.stdout.decode("utf-8", errors="replace")
    pages = []
    for page in re.findall(r"<page[^>]*>(.*?)</page>", doc, re.S):
        words = [(float(a), float(b), float(c), float(d), htmllib.unescape(t).strip())
                 for a, b, c, d, t in WORD_RE.findall(page)]
        pages.append([w for w in words if w[4]])
    return pages


def group_lines(words):
    """Join words that share a baseline. pdftotext can split a bullet symbol,
    its text and a right-aligned date into separate blocks."""
    lines = []
    for word in sorted(words, key=lambda w: (w[1] + w[3]) / 2):
        middle = (word[1] + word[3]) / 2
        if lines:
            last = lines[-1][-1]
            if middle - (last[1] + last[3]) / 2 < 0.4 * (last[3] - last[1]):
                lines[-1].append(word)
                continue
        lines.append([word])
    return [sorted(line) for line in lines]


def find_bullets(lines):
    """Return bullets, each a list of (indent, x1, text) lines."""
    bullets, current = [], None
    for line in lines:
        text = " ".join(w[4] for w in line)
        x1 = max(w[2] for w in line)
        if line[0][4] in BULLETS and len(line) > 1:
            current = [(line[1][0], x1, text.split(" ", 1)[1])]
            bullets.append(current)
        elif current and abs(line[0][0] - current[0][0]) < 4:
            current.append((current[0][0], x1, text))
        else:
            current = None
    return bullets


def main(pdf):
    pages = read_pages(pdf)
    print(f"Pages: {len(pages)}")
    short = full = long = found = 0
    for number, words in enumerate(pages, 1):
        if not words:
            continue
        right = max(w[2] for w in words)
        bullets = find_bullets(group_lines(words))
        if not bullets:
            continue
        found += len(bullets)
        print(f"\n-- page {number} --  (fill: 1.00 = reaches right margin)")
        for bullet in bullets:
            for i, (indent, x1, text) in enumerate(bullet):
                fill = (x1 - indent) / (right - indent)
                flags = []
                if i == len(bullet) - 1:
                    if len(bullet) > MAX_LINES:
                        flags.append(f"{len(bullet)} lines, trim to {MAX_LINES}")
                        long += 1
                    if len(bullet) > 1 and fill < SHORT:
                        flags.append("short last line, add a sourced detail or trim")
                        short += 1
                    elif fill > FULL:
                        flags.append("very full, may wrap in Word")
                        full += 1
                tag = "    " if i else "  * "
                note = "  <- " + "; ".join(flags) if flags else ""
                print(f"{tag}{fill:4.2f}  {text[:85]}{note}")
    if not found:
        print("\nNo bullets found. Check that the PDF has real text, not a scan.")
    print(f"\nBullets: {found}   Over {MAX_LINES} lines: {long}   "
          f"Short last lines: {short}   Very full lines: {full}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: line_fill.py resume.pdf")
    main(sys.argv[1])
