# Build Your Resume

A free, guided resume workflow for Claude and Gemini. Type `/build-your-resume`, answer a few questions, see how you compare to what employers in your field ask for, and go from old resumes to a finished one that fits the job, with a cover letter if you want it. It is tested in Claude Code and set up for claude.ai, the Gemini app and Google Antigravity.

One rule runs through all of it: **nothing is invented**. The skills reword, reorder and trim what you give them. When a fact is missing, they ask.

## How it works

```mermaid
flowchart TD
    start(["Type /build-your-resume"]) --> first{"First time?"}
    first -- Yes --> setup["Setup: upload your old resume or skip,<br/>then list your target roles"]
    first -- No --> back["Welcome back:<br/>uses your saved setup"]
    setup --> picks["Follow-ups: job posting?<br/>template? anything new?"]
    back --> picks
    picks --> bench["Step 1: Benchmark<br/>what employers ask for"]
    bench --> merge{"Need a new<br/>baseline?"}
    merge -- Yes --> rebuild["Step 2: Rebuild<br/>one baseline resume"]
    rebuild --> approve["You approve the draft"]
    approve --> review["Step 3: HR review<br/>score and fix list"]
    merge -- No --> review
    review --> numbers["Step 4: Numbers<br/>you answer a few questions"]
    numbers --> posting{"Job posting?"}
    posting -- Yes --> tailor["Step 5: Tailor<br/>to the job"]
    posting -- No --> ats["Step 6: ATS check<br/>format and key terms"]
    tailor --> ats
    ats --> polish["Step 7: Polish<br/>wording and layout"]
    polish --> final["Finished resume<br/>shown in the chat"]
    final --> ask{"Cover letter?"}
    ask -- Yes --> letter["Step 8: Cover letter"]
    ask -- No --> save(["Files and log saved<br/>for next time"])
    letter --> save

    classDef you fill:#fff3d6,stroke:#b7791f,color:#3d2c00
    classDef skill fill:#e3eefc,stroke:#2b6cb0,color:#10294d
    classDef done fill:#e2f4e8,stroke:#2f855a,color:#12351f
    class setup,picks,approve,numbers,first,merge,posting,ask you
    class bench,rebuild,review,tailor,ats,polish,letter skill
    class start,back,final,save done
```

Blue boxes are skills that do the work. Yellow boxes are where you answer, approve, or where your answers set the path.

## Quick start

| You use | Go to |
|---|---|
| Claude Code | The steps below |
| claude.ai | [Use in claude.ai](#use-in-claudeai) |
| Gemini app or gemini.google.com | [Use in Gemini](#use-in-gemini) |
| Antigravity or Gemini CLI | [Use in Gemini](#use-in-gemini) |

For Claude Code, run these one at a time:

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

## What happens at each step

1. **First setup, once only.** Upload your old resume, or say "skip". Then list every role and industry you are aiming for, first choice first.
2. **A few follow-ups.** Do you have a job posting? Which template do you want? Is there anything new to add? Rough notes are fine. If you skipped the upload, it asks about your background instead.
3. **The route.** It picks a path based on your answers and runs each step:

   | You have | What it runs |
   |---|---|
   | Old versions, new work or no resume, and a posting | Benchmark, rebuild, HR review, numbers, tailor, ATS check, polish |
   | Old versions, new work or no resume, and no posting | Benchmark, rebuild, HR review, numbers, ATS check, polish |
   | One resume and a posting | Benchmark, HR review, numbers, tailor, ATS check, polish |
   | One resume, no posting | Benchmark, HR review, numbers, ATS check, polish |

   The benchmark reads similar job postings, sample resumes and career guides on the web. It searches for the role, never for you. Say "skip the benchmark" to leave it out.

4. **Your check.** It stops for you to approve the baseline draft and to answer questions about missing facts, conflicts and numbers.
5. **The finished files.** It shows the resume in the chat where the app supports it, along with the Word file.
6. **Cover letter.** It asks if you want one.
7. **Saved for next time.** It keeps your baseline, your facts and a log of which resume goes to which job, so the next application needs fewer questions.

### What it remembers

After the first setup, it saves a short profile on your computer at `~/.build-your-resume/profile.md`. It holds the name on your resume, where your files are, your template and your target roles. It does not hold your contact details or job history, and the skills do not upload it anywhere. As with any file Claude or Gemini reads, its text becomes part of your chat.

- To change it, type `/build-your-resume setup`.
- To start over, delete the file.
- In claude.ai and the Gemini app, files may not carry over between chats. There, it uses the app's memory if you allow it, or gives you a profile file to attach next time.

## What you need

**To start:** any one of the apps in the quick start table. The skills themselves need nothing else.

**For the layout check and PDF preview on your own computer:** three free tools. Without them the workflow still runs, but it can't measure how your bullets fit or show a preview.

| Tool | What it is for | macOS (Homebrew) | Debian or Ubuntu |
|---|---|---|---|
| Python 3 | Runs the line checker | `brew install python` | `sudo apt install python3` |
| Poppler | Reads the PDF | `brew install poppler` | `sudo apt install poppler-utils` |
| LibreOffice | Turns the .docx into a PDF | `brew install --cask libreoffice` | `sudo apt install libreoffice` |

The macOS commands use [Homebrew](https://brew.sh). You do not need Microsoft Word to run the workflow, but open the final file in Word once before you send it.

## The skills

`/build-your-resume` runs these for you. To run just one, add its word after the command, such as `/build-your-resume review`. You can also ask in plain words, such as "review my resume". Type `/build-your-resume more` to see the list.

| Order | Word to type | Skill | What it does |
|---|---|---|---|
| 1 | `benchmark` | `benchmark-role` | Researches what employers and strong resumes in your target role have in common, compares yours, and links every source |
| 2 | `merge only` | `rebuild-resume` | Merges old resume versions and new experience into one baseline .docx, on your own Word template |
| 3 | `review` | `hr-review` | Reads the resume like a recruiter and an applicant tracking system, then ranks what to fix. It never rewrites. |
| 4 | `numbers` | `resume-quantifier` | Helps you find the real numbers behind vague bullets, with simple questions and clear math |
| 5 | `tailor` | `tailor-resume` | Fits the baseline to one job posting |
| 6 | `ats` | `resume-ats-optimizer` | Checks that hiring software can read the file, and matches your real experience to the posting's key terms |
| 7 | `polish` | `polish-bullets` | Tightens the bullets and makes them fill their lines without adding a page |
| 8 | `letter` | `cover-letter` | Writes a one-page letter from the tailored resume and the posting |
| Before and after | `versions` | `resume-version-manager` | Keeps one baseline, a folder for each application and a log of what went where |

You do not need to remember any of these. Just say what you want:

| You say | What runs |
|---|---|
| "Rebuild my resume" or "help me with my resume" | The full guided workflow |
| "How does my resume compare?" | `benchmark-role` |
| "Merge my old resumes" | `rebuild-resume` |
| "Check my resume" or "should I apply?" | `hr-review` |
| "Add numbers to my resume" | `resume-quantifier` |
| "Match my resume to this posting" | `tailor-resume` |
| "What keywords am I missing?" | `resume-ats-optimizer` |
| "Make it fit on one page" | `polish-bullets` |
| "Write a cover letter" | `cover-letter` |
| "Which resume did I send?" | `resume-version-manager` |

For each new job, run `/build-your-resume` again with the same baseline and the new posting.

## Use in claude.ai

1. In claude.ai, open **Settings > Capabilities** and turn on code execution and file creation. On a Team or Enterprise plan, an owner may need to allow it first.
2. Download these ten files. Do not unzip them.
   - [build-your-resume.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/build-your-resume.zip)
   - [benchmark-role.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/benchmark-role.zip)
   - [rebuild-resume.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/rebuild-resume.zip)
   - [hr-review.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/hr-review.zip)
   - [resume-quantifier.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/resume-quantifier.zip)
   - [tailor-resume.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/tailor-resume.zip)
   - [resume-ats-optimizer.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/resume-ats-optimizer.zip)
   - [polish-bullets.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/polish-bullets.zip)
   - [cover-letter.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/cover-letter.zip)
   - [resume-version-manager.zip](https://github.com/Natchaponsor/build-your-resume/releases/latest/download/resume-version-manager.zip)

   On a Mac, Safari may unzip downloads on its own. If you get folders instead of ZIP files, right-click each folder and choose **Compress**.
3. Go to **Customize > Skills**, choose **Add**, then **Upload skill**, and add each ZIP file.
4. Start a chat, attach your resume and say "rebuild my resume".

The guided workflow needs all ten, since `build-your-resume` runs the others. If you want the sample template, attach [resume-template.docx](examples/resume-template.docx) to the chat too.

Upload `rebuild-resume` along with `polish-bullets`. The line checker lives inside `rebuild-resume`, and `polish-bullets` borrows it. Without it, `polish-bullets` can only check the layout by eye.

## Use in Gemini

This setup follows Google's current docs, but it has not been tested in every app yet. If something does not work, please open an issue.

**Gemini app on the web**

1. Download the same ten ZIP files listed [above](#use-in-claudeai).
2. Go to [gemini.google.com](https://gemini.google.com) and open **Customize > Skills**. If you do not see **Customize**, click **More** first.
3. Choose **Create**, then **Upload**, and add each ZIP file.
4. In a chat, attach your resume, type `/` and pick `build-your-resume`.

Google says you must be 18 or over to use skills in Gemini.

**Antigravity CLI**

```bash
agy plugin install https://github.com/Natchaponsor/build-your-resume
```

Then type `/build-your-resume`.

**Gemini CLI**

```bash
gemini extensions install https://github.com/Natchaponsor/build-your-resume
```

Then type `/build-your-resume`. Google has replaced Gemini CLI with Antigravity CLI for free accounts.

**Other tools**

Each folder in [skills](skills) uses the open Agent Skills format. Many AI coding tools can read them if you copy the folders into the tool's skills folder, often `.agents/skills/`.

## Examples

The [examples](examples) folder has files to try before you use your own:

- [resume-template.docx](examples/resume-template.docx): a blank one-page Word template
- [sample-resume.docx](examples/sample-resume.docx): a resume for Avery Sample, a made-up person
- [sample-job-posting.md](examples/sample-job-posting.md): a posting from a made-up company

The sample resume has problems on purpose, such as a vague bullet, a bullet that runs too long and a claim that does not match the dates. See if `hr-review` finds them.

**build-your-resume**
> /build-your-resume rebuild my resume

You are asked for your old resume and your target roles, then get a few follow-up questions, a route, and then each step in turn, ending with a finished resume in the chat and the offer of a cover letter.

**benchmark-role**
> How does sample-resume.docx compare to what employers want in an operations analyst at an online store?

You get a table of what similar postings ask for, how the resume measures up, a few questions for you and a link to every source.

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

**resume-quantifier**
> Help me add real numbers to sample-resume.docx.

You get a few easy questions, then a table that shows each new bullet and where its number came from.

**resume-ats-optimizer**
> Is sample-resume.docx ATS friendly for sample-job-posting.md?

You get a list of format problems, a list of which key terms your work proves, and the honest gaps.

**resume-version-manager**
> Which resume did I send to Tamsin & Vale Home?

You get the file, the date and the baseline it came from.

**cover-letter**
> Write a cover letter for sample-job-posting.md from my tailored resume. Here is an old letter so you can match how I write.

You get a one-page letter and a list of where each claim came from.

## Run the checks yourself

```bash
python3 skills/rebuild-resume/scripts/line_fill.py resume.pdf
```

To check a file for hiring software:

```bash
python3 skills/resume-ats-optimizer/scripts/ats_check.py resume.docx --keywords keywords.txt
```

The first script prints the page count and how full each bullet line is, from 0 to 1. It flags bullets over two lines, short last lines and lines so full that Word may wrap them.

## Limits

- **Check every fact yourself.** Claude can misread a file or word something too strongly. You are the one who has to back it up in an interview.
- **Test the file in Word.** Line breaks can differ between LibreOffice, Google Docs and Word. Open the final .docx in Word before you send it.
- **No tool can promise to beat an ATS.** Systems differ, and many only store and search resumes for a person to read.
- **The fit score is an estimate.** It helps you compare drafts for the same job. It does not predict what an employer or its software will do.
- **The benchmark is a small sample.** It reads a few public pages, and many job links are expired or blocked. It shows what is common, not what will get you hired.
- **Some job links will not open.** Many job sites need a login. Paste the text or share a screenshot instead.
- **Best with simple layouts.** Resumes with text boxes, columns or tables are harder to edit and measure, and harder for hiring software to read.
- **Keep your own files private.** If you copy this repo, do not commit your real resume. The `.gitignore` blocks .docx and .pdf files outside the examples.

## Contributing

Issues and pull requests are welcome. To build the ZIP files for a release, run `python3 tools/build_zips.py`. Use made-up people and companies in every example.

## Credits

The ideas for `resume-ats-optimizer`, `resume-quantifier`, `resume-version-manager` and support for several AI tools came from [ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) by Paramchoudhary (MIT License). The skills here are written from scratch and follow a stricter rule: no estimated number or keyword goes in unless you confirm it.

## License

[MIT](LICENSE)
