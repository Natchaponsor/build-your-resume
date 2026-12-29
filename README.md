# Build Your Resume

Five free Claude skills that cover the whole resume journey, from a pile of old versions to a tailored resume and a cover letter. They work in Claude Code and in claude.ai.

One rule runs through all of them: **nothing is invented**. The skills reword, reorder and trim what you give them. When a fact is missing, they ask.

## The journey

| Order | Skill | What it does |
|---|---|---|
| 1 | `rebuild-resume` | Merges old resume versions and new experience into one baseline .docx, on your own Word template |
| 2 | `hr-review` | Reads the resume like a recruiter and an applicant tracking system, then ranks what to fix. It never rewrites. |
| 3 | `tailor-resume` | Fits the baseline to one job posting |
| 4 | `polish-bullets` | Tightens the bullets and makes them fill their lines without adding a page |
| 5 | `cover-letter` | Writes a one-page letter from the tailored resume and the posting |

You can start anywhere. If you already have a resume you like, begin with `hr-review`. For each new job, repeat steps 3 to 5 with the same baseline.

## Install in Claude Code

Run these inside Claude Code:

```
/plugin marketplace add Natchaponsor/build-your-resume
```

```
/plugin install build-your-resume@build-your-resume
```

If the skills do not show up, run `/reload-plugins` or start a new session.

Then ask in your own words, or call a skill by name:

```
/build-your-resume:hr-review
```

### Tools for the layout check

`rebuild-resume` and `polish-bullets` measure how full each bullet line is. On your own computer, that needs:

- **Python 3**
- **Poppler**, which includes `pdftotext`. macOS: `brew install poppler`. Debian or Ubuntu: `sudo apt install poppler-utils`.
- **LibreOffice**, to turn a .docx into a PDF. You can skip it and save the PDF from Word yourself.

The other skills do not need any of these.

## Use in claude.ai

1. In claude.ai, open **Settings > Capabilities** and turn on code execution and file creation. On a Team or Enterprise plan, an owner may need to allow it first.
2. Download this repo and make one ZIP file per skill. From the repo folder:

   ```bash
   mkdir -p dist && cd skills && for s in */; do zip -r "../dist/${s%/}.zip" "$s"; done
   ```

3. Go to **Customize > Skills**, choose **Add**, then **Upload skill**, and add each ZIP file.
4. Start a chat, attach your resume and ask for what you need.

Upload `rebuild-resume` along with `polish-bullets`. The line checker lives inside `rebuild-resume`, and `polish-bullets` borrows it. Without it, `polish-bullets` can only check the layout by eye.

## Examples

The [examples](examples) folder has files to try before you use your own:

- [resume-template.docx](examples/resume-template.docx): a blank one-page Word template
- [sample-resume.docx](examples/sample-resume.docx): a resume for Avery Sample, a made-up person
- [sample-job-posting.md](examples/sample-job-posting.md): a posting from a made-up company

The sample resume has problems on purpose, such as a vague bullet, a bullet that runs too long and a claim that does not match the dates. See if `hr-review` finds them.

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
