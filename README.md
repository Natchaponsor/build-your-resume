# Build Your Resume

A free, guided resume workflow for Claude. Type `/build-your-resume`, answer a few questions, and go from old resumes to a finished one that fits the job, with a cover letter if you want it. It works in Claude Code and in claude.ai.

One rule runs through all of it: **nothing is invented**. The skills reword, reorder and trim what you give them. When a fact is missing, they ask.

## Quick start

Run these inside Claude Code, one at a time:

```
/plugin marketplace add Natchaponsor/build-your-resume
```

```
/plugin install build-your-resume@build-your-resume
```

Then open a folder with your resume files and type:

```
/build-your-resume
```

If the command does not show up, run `/reload-plugins` or start a new session.

## What happens

1. **Quick picks.** Do you have a job posting? Which template do you want: your old resume, the sample one or another file? Is there anything new to add?
2. **Your notes.** You type your target role and any new achievements in the chat. Rough notes are fine.
3. **The route.** It picks a path based on your answers and runs each step:

   | You have | What it runs |
   |---|---|
   | Old versions or new work, and a posting | Rebuild, HR review, tailor, polish |
   | Old versions or new work, no posting | Rebuild, HR review, polish |
   | One resume and a posting | HR review, tailor, polish |
   | One resume, no posting | HR review, polish |

4. **Your check.** It stops for you to approve the baseline draft and to answer questions about missing or conflicting facts.
5. **The finished files.** It shows the resume in the chat where the app supports it, along with the Word file.
6. **Cover letter.** It asks if you want one.

## What you need

**To start:** Claude Code, or a claude.ai account with code execution turned on. The skills themselves need nothing else.

**For the layout check and PDF preview in Claude Code:** three free tools. Without them the workflow still runs, but it can't measure how your bullets fit or show a preview.

| Tool | What it is for | macOS (Homebrew) | Debian or Ubuntu |
|---|---|---|---|
| Python 3 | Runs the line checker | `brew install python` | `sudo apt install python3` |
| Poppler | Reads the PDF | `brew install poppler` | `sudo apt install poppler-utils` |
| LibreOffice | Turns the .docx into a PDF | `brew install --cask libreoffice` | `sudo apt install libreoffice` |

The macOS commands use [Homebrew](https://brew.sh). You do not need Microsoft Word to run the workflow, but open the final file in Word once before you send it.

## The skills

`/build-your-resume` runs these for you. You can also run any of them alone, such as `/build-your-resume:hr-review`.

| Order | Skill | What it does |
|---|---|---|
| 1 | `rebuild-resume` | Merges old resume versions and new experience into one baseline .docx, on your own Word template |
| 2 | `hr-review` | Reads the resume like a recruiter and an applicant tracking system, then ranks what to fix. It never rewrites. |
| 3 | `tailor-resume` | Fits the baseline to one job posting |
| 4 | `polish-bullets` | Tightens the bullets and makes them fill their lines without adding a page |
| 5 | `cover-letter` | Writes a one-page letter from the tailored resume and the posting |

For each new job, run `/build-your-resume` again with the same baseline and the new posting.

## Use in claude.ai

1. In claude.ai, open **Settings > Capabilities** and turn on code execution and file creation. On a Team or Enterprise plan, an owner may need to allow it first.
2. Download these six files. Do not unzip them.
   - [build-your-resume.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/build-your-resume.zip)
   - [rebuild-resume.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/rebuild-resume.zip)
   - [hr-review.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/hr-review.zip)
   - [tailor-resume.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/tailor-resume.zip)
   - [polish-bullets.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/polish-bullets.zip)
   - [cover-letter.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/cover-letter.zip)

   On a Mac, Safari may unzip downloads on its own. If you get folders instead of ZIP files, right-click each folder and choose **Compress**.
3. Go to **Customize > Skills**, choose **Add**, then **Upload skill**, and add each ZIP file.
4. Start a chat, attach your resume and say "rebuild my resume".

The guided workflow needs all six, since `build-your-resume` runs the others. If you want the sample template, attach [resume-template.docx](examples/resume-template.docx) to the chat too.

Upload `rebuild-resume` along with `polish-bullets`. The line checker lives inside `rebuild-resume`, and `polish-bullets` borrows it. Without it, `polish-bullets` can only check the layout by eye.

## Examples

The [examples](examples) folder has files to try before you use your own:

- [resume-template.docx](examples/resume-template.docx): a blank one-page Word template
- [sample-resume.docx](examples/sample-resume.docx): a resume for Avery Sample, a made-up person
- [sample-job-posting.md](examples/sample-job-posting.md): a posting from a made-up company

The sample resume has problems on purpose, such as a vague bullet, a bullet that runs too long and a claim that does not match the dates. See if `hr-review` finds them.

**build-your-resume**
> /build-your-resume rebuild my resume

You get a few questions, a route, and then each step in turn, ending with a finished resume in the chat and the offer of a cover letter.

**rebuild-resume**
> Here are my resumes from 2023 and 2025, plus notes on my new job. Merge them into one baseline on resume-template.docx.

You get a list of conflicts to settle ("one version says 12%, the other says 18%"), a draft to approve, and then the .docx.

**hr-review**
> Review sample-resume.docx for the job in sample-job-posting.md.

You get a fit score with its math, a coverage table, red flags and up to 5 ranked fixes.

**tailor-resume**
> Tailor sample-resume.docx to sample-job-posting.md.

You get a draft, a list of every change, and an honest note on what the resume does not cover.

**polish-bullets**
> Polish the bullets in sample-resume.docx. One of them runs too long.

You get a new .docx, plus a before and after table.

**cover-letter**
> Write a cover letter for sample-job-posting.md from my tailored resume. Here is an old letter so you can match how I write.

You get a one-page letter and a list of where each claim came from.

## Check the line fit yourself

```bash
python3 skills/rebuild-resume/scripts/line_fill.py resume.pdf
```

It prints the page count and how full each bullet line is, from 0 to 1. It flags bullets over two lines, short last lines and lines so full that Word may wrap them.

## Limits

- **Check every fact yourself.** Claude can misread a file or word something too strongly. You are the one who has to back it up in an interview.
- **Test the file in Word.** Line breaks can differ between LibreOffice, Google Docs and Word. Open the final .docx in Word before you send it.
- **The fit score is an estimate.** It helps you compare drafts for the same job. It does not predict what an employer or its software will do.
- **Some job links will not open.** Many job sites need a login. Paste the text or share a screenshot instead.
- **Best with simple layouts.** Resumes with text boxes, columns or tables are harder to edit and measure, and harder for hiring software to read.
- **Keep your own files private.** If you copy this repo, do not commit your real resume. The `.gitignore` blocks .docx and .pdf files outside the examples.

## Contributing

Issues and pull requests are welcome. Use made-up people and companies in every example.

## License

[MIT](LICENSE)
