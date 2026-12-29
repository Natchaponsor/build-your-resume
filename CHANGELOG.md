# Changelog

This project follows [Semantic Versioning](https://semver.org).

## 0.3.0 - 2026-12-30

- `benchmark-role`: researches similar job postings, sample resumes and career guides, then compares your resume to them, with a link for every finding
- `build-your-resume`: runs the benchmark first and uses it to choose questions and true facts to lead with. You can skip it.
- `build-your-resume` now opens with one setup message: upload an old resume or skip, and list every role and industry you want. It shows once, then a saved profile takes over. `/build-your-resume setup` changes it.
- `resume-quantifier`: helps people find real numbers for vague bullets
- `resume-ats-optimizer`: checks the file for hiring software and compares key terms, with a new script, `ats_check.py`
- `resume-version-manager`: keeps a baseline, a folder for each application and a log
- Only `/build-your-resume` shows in the Claude Code menu. Add a word to run one step, such as `/build-your-resume review`, or ask in plain words.
- Each skill now knows more everyday phrases, such as "check my resume" or "make it fit on one page", with no phrase shared between two skills.
- Gemini support: the skills upload to the Gemini app, and the repo installs in Antigravity CLI and Gemini CLI

## 0.2.0 - 2026-12-30

- `build-your-resume`: a guided workflow, started with `/build-your-resume`. It asks a few questions, picks a path, runs the other skills in order, shows the finished files in the chat and offers a cover letter.
- `rebuild-resume`: can use the sample template, and now leaves start-to-finish requests to `build-your-resume`

## 0.1.0 - 2026-12-30

First release.

- `rebuild-resume`: merge old resume versions and new experience into one baseline .docx
- `hr-review`: review a resume like a recruiter and an applicant tracking system
- `tailor-resume`: fit the baseline to one job posting
- `polish-bullets`: tighten bullets and fix how they fill their lines
- `cover-letter`: write a one-page letter from the resume and the posting
- `line_fill.py`: measure how full each bullet line is in a resume PDF
- A blank Word template, a made-up sample resume and a made-up job posting
