---
name: resume-version-manager
description: Keep resume versions organized, with one baseline, a folder for each application and a simple log of what was sent where. Use when someone says "which resume did I send", "save this version", "organize my resumes", "I have too many resume files", "track my applications", "where did I apply", "I sent my application", "I got an interview", "update my application status", "find my latest resume" or "compare these two resumes". It copies and logs files and never deletes or overwrites the originals.
user-invocable: false
---

# Resume Version Manager

Keep one true baseline, one folder per application and one log, so the person always knows which resume went where.

## Ground rules

- Never delete, move, rename or overwrite the person's existing files. Copy them. If something should be cleaned up, list it and let them do it.
- Log only what the person said or what the files show. Do not guess that a resume was sent, or on what date.
- These files are private. Before saving inside a git project, check whether it has a remote. If it does, warn the person and suggest a folder outside it.
- Write in plain language a 12th-grade reader understands. Do not use em-dashes.

## The folder

If `~/.build-your-resume/profile.md` exists, use the files folder it names, and update that line if the folder changes. Otherwise, use the folder the person already has. If there is none, suggest this one and ask where to put it:

```
resume-files/
├── resume-log.md
├── fact-bank.md
├── baseline/
│   └── resume-baseline-2026-01-15.docx
└── applications/
    └── 2026-01-20-example-company-operations-analyst/
        ├── resume.docx
        ├── resume.pdf
        ├── cover-letter.docx
        └── job-posting.md
```

- **Baseline:** the newest dated file is the current one. A change makes a new dated copy.
- **Fact bank:** every true bullet, number and detail, even those that did not fit. Note where each came from, and how any estimate was made.
- **Job posting:** save the text, because postings disappear. If the text was not shared, save the link and the date.

If a folder with that name already exists, add `-2` to the new one.

## The log

`resume-log.md` has one row per application:

```
| Made | Company | Role | Resume | Baseline used | Letter | Sent | Status | Next step |
|---|---|---|---|---|---|---|---|---|
| 2026-01-20 | Example Company | Operations Analyst | applications/2026-01-20-example-company-operations-analyst/resume.docx | 2026-01-15 | Yes | Not yet | Ready to send | Apply by Jan 30 |
```

Use a simple status: Ready to send, Sent, Interview, Offer, Closed. Leave "Sent" as "Not yet" until the person says they sent it.

## What to do for each request

- **Save a version:** make the application folder, copy in the final files and the posting, and add a row.
- **"Which one did I send?":** read the log and give the file, the date and the baseline. If it is not logged, look at file names and dates, and say that it is a best guess.
- **Update a status:** change that row only, and show the new row.
- **New job, number or project:** add it to the fact bank, make a new dated baseline with rebuild-resume, and list applications marked "Ready to send" that used the old one. Do not change those files unless asked.
- **Compare two versions:** list what was added, cut, moved and reworded. Point out any number, title or date that does not match between them, since that could be a mistake.
- **Too many loose files:** list what you found, group them by role or company, and suggest which is the baseline. Copy them into the folder only after the person agrees.

## Where files can't be saved

In some chat apps, files do not stay between chats. There, give the person `resume-log.md` and `fact-bank.md` as downloads along with the resume, and ask them to attach both next time.

## Next step

For a new posting, use **tailor-resume** with the current baseline. To run everything in order, use **build-your-resume**.
