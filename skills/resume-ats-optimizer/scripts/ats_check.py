#!/usr/bin/env python3
"""Check how easily hiring software can read a resume, and where key terms appear.

Usage: python3 ats_check.py resume.docx [--keywords keywords.txt]

Reads .docx with no extra tools. Reading .pdf needs pdftotext (poppler).
In the keywords file, put one term per line. Add other wordings after a "|":
    WMS | warehouse management system
Lines that start with # are ignored.
"""
import argparse
import re
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A_BLIP = "{http://schemas.openxmlformats.org/drawingml/2006/main}blip"
V_IMAGE = "{urn:schemas-microsoft-com:vml}imagedata"
MC_FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"

HEADINGS = {
    "summary": "Summary", "professional summary": "Summary", "profile": "Summary", "objective": "Summary",
    "experience": "Experience", "work experience": "Experience", "professional experience": "Experience",
    "employment": "Experience", "employment history": "Experience", "work history": "Experience",
    "relevant experience": "Experience", "leadership experience": "Experience",
    "volunteer experience": "Experience", "projects": "Projects", "education": "Education",
    "skills": "Skills", "technical skills": "Skills", "skills and tools": "Skills", "additional": "Skills",
    "additional information": "Skills", "certifications": "Skills", "languages": "Skills",
}
WORK = {"Experience", "Projects", "Education"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(r"\+?\d[\d\s().-]{7,}\d|\(\d{3}\)\s*\d{3}[\s.-]\d{4}")
MONTHS = "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec"
LONG = "January|February|March|April|June|July|August|September|October|November|December"
DATE_STYLES = {
    "short month (Mar 2024)": re.compile(rf"\b(?:{MONTHS})\.? \d{{4}}\b"),
    "full month (March 2024)": re.compile(rf"\b(?:{LONG}) \d{{4}}\b"),
    "numbers (03/2024)": re.compile(r"\b\d{1,2}/\d{4}\b"),
    "years only (2023 - 2024)": re.compile(r"(?<![A-Za-z/] )(?<![/\d])\b(?:19|20)\d{2} ?[-\u2013] ?(?:(?:19|20)\d{2}|Present)\b"),
}


def paragraph_text(p):
    """Text of one paragraph. A paragraph inside a text box is read on its own."""
    out = []

    def walk(node):
        for e in node:
            if e.tag == W + "t":
                out.append(e.text or "")
            elif e.tag in (W + "tab", W + "br"):
                out.append(" ")
            elif e.tag != W + "p":
                walk(e)

    walk(p)
    return "".join(out).strip()


def drop_fallbacks(root):
    """Word stores drawings twice. Remove the older copy so nothing counts double."""
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag == MC_FALLBACK:
                parent.remove(child)
    return root


def read_docx(path):
    problems = []
    try:
        z = zipfile.ZipFile(path)
        root = drop_fallbacks(ET.fromstring(z.read("word/document.xml")))
    except OSError as error:
        sys.exit(f"Could not open {path}: {error.strerror}")
    except (zipfile.BadZipFile, KeyError, ET.ParseError):
        sys.exit(f"Could not read {path} as a .docx file.")
    boxes = list(root.iter(W + "txbxContent"))
    if boxes:
        problems.append(f"{len(boxes)} text box(es). Some systems skip the text inside.")
    tables = list(root.iter(W + "tbl"))
    if tables:
        problems.append(f"{len(tables)} table(s). Text may be read out of order.")
    if any(int(c.get(W + "num", "1")) > 1 for c in root.iter(W + "cols")):
        problems.append("More than one column. Lines may be mixed together.")
    if any(e.tag in (A_BLIP, V_IMAGE) for e in root.iter()):
        problems.append("Contains an image. Any text inside it can't be read.")
    for name in z.namelist():
        if re.fullmatch(r"word/(?:header|footer)\d*\.xml", name):
            text = " ".join(filter(None, map(paragraph_text, ET.fromstring(z.read(name)).iter(W + "p"))))
            if EMAIL.search(text) or PHONE.search(text):
                problems.append("Contact details are in the page header or footer. Move them into the body.")
            elif text.strip():
                problems.append(f'Text in the page header or footer may be skipped: "{text[:50]}"')
    lines = [paragraph_text(p) for p in root.iter(W + "p")]
    return [x for x in lines if x], problems


def read_pdf(path):
    try:
        run = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True)
    except FileNotFoundError:
        sys.exit("pdftotext was not found. Install poppler, or check the .docx file instead.")
    if run.returncode:
        sys.exit(f"pdftotext could not read {path}: {run.stderr.decode(errors='replace').strip()}")
    lines = [x.strip() for x in run.stdout.decode("utf-8", errors="replace").splitlines() if x.strip()]
    problems = []
    if len(" ".join(lines)) < 200:
        problems.append("Almost no text found. This may be a scan or an image.")
    problems.append("Note: tables, columns and text boxes can only be checked in the .docx file.")
    return lines, problems


def split_sections(lines):
    sections, current = {"Top": []}, "Top"
    for line in lines:
        key = re.sub(r"[^a-z ]", "", line.lower().replace("&", "and")).strip()
        if key in HEADINGS:
            current = HEADINGS[key]
            sections.setdefault(current, [])
        else:
            sections[current].append(line)
    return {name: " ".join(body) for name, body in sections.items()}


def count(term, text):
    body = r"\s+".join(map(re.escape, term.split()))
    return len(re.findall(rf"(?<![\w+#]){body}(?:s|es)?(?![\w+#])", text, re.I))


def check_text(lines, sections):
    text, problems = "\n".join(lines), []
    if not EMAIL.search(text):
        problems.append("No email address found in the body.")
    if not PHONE.search(text):
        problems.append("No phone number found in the body.")
    for name in ("Experience", "Education", "Skills"):
        if name not in sections:
            problems.append(f"No standard heading found for {name}.")
    styles = [name for name, rx in DATE_STYLES.items() if rx.search(text)]
    if len(styles) > 1:
        problems.append("Mixed date styles: " + ", ".join(styles) + ".")
    if re.search("[\u2600-\u27bf\U0001f300-\U0001faff]", text):
        problems.append("Contains icons or emoji. Use plain text.")
    return problems


def check_terms(path, sections):
    groups = {"In your work": [], "Listed only": [], "Other words": [], "Missing": []}
    try:
        rows = open(path, encoding="utf-8").read().splitlines()
    except OSError as error:
        sys.exit(f"Could not read the keywords file: {error}")
    for row in rows:
        names = [x.strip() for x in row.split("|") if x.strip()]
        if not names or names[0].startswith("#"):
            continue
        found = {s: count(names[0], t) for s, t in sections.items()}
        found = {s: n for s, n in found.items() if n}
        where = ", ".join(f"{s} x{n}" for s, n in found.items())
        if WORK & found.keys():
            groups["In your work"].append(f"{names[0]} ({where})")
        elif found:
            groups["Listed only"].append(f"{names[0]} ({where})")
        else:
            other = [a for a in names[1:] if any(count(a, t) for t in sections.values())]
            if other:
                groups["Other words"].append(f'{names[0]} (resume says "{other[0]}")')
            else:
                groups["Missing"].append(names[0])
    return groups


def main():
    ap = argparse.ArgumentParser(description="Check a resume for hiring software.")
    ap.add_argument("resume")
    ap.add_argument("--keywords")
    args = ap.parse_args()
    if args.resume.lower().endswith(".docx"):
        lines, problems = read_docx(args.resume)
    elif args.resume.lower().endswith(".pdf"):
        lines, problems = read_pdf(args.resume)
    else:
        sys.exit("Use a .docx or .pdf file.")
    sections = split_sections(lines)
    problems += check_text(lines, sections)
    notes = [p[6:] for p in problems if p.startswith("Note: ")]
    problems = [p for p in problems if not p.startswith("Note: ")]
    print(f"Format problems: {len(problems)}")
    for p in problems:
        print(f"  - {p}")
    for n in notes:
        print(f"  Note: {n}")
    print("Sections found: " + (", ".join(s for s in sections if s != "Top") or "none"))
    if args.keywords:
        groups = check_terms(args.keywords, sections)
        total = sum(map(len, groups.values()))
        print(f"\nKey terms: {total}")
        for name, items in groups.items():
            print(f"  {name}: {len(items)}")
            for item in items:
                print(f"    - {item}")
        print("\nA word match is not proof. Read each line before you trust it.")


if __name__ == "__main__":
    main()
