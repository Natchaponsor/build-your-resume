---
name: rebuild-resume
description: Merge old resume versions and new experience into one baseline resume, as a one-page .docx on the person's own Word template. Use when someone wants only this step and says "merge my old resumes", "combine these resumes", "make a master resume", "make a new baseline resume", "put my resume in this template" or "turn these versions into one", or when build-your-resume reaches it. For a general request such as rebuilding or updating a resume, use build-your-resume. To fit a resume to a job posting, use tailor-resume.
user-invocable: false
---

# Rebuild Resume

Turn a pile of old resume versions and new experience into one clean baseline resume. The baseline is the master copy that later gets tailored for each job, so accuracy matters more than polish. Every claim must trace back to something the person wrote or said.

## Ground rules

- Never invent a metric, title, team size, tool or outcome. Reword, merge, reorder and trim only. If a bullet needs a fact you don't have, ask.
- When two versions disagree (different numbers, or different credit for the same result), do not pick silently. List the conflict and ask. If the person is not available to answer, use the most recent version and flag it.
- Keep the person's real titles. If they want a different title shown, use what they say, and keep honest labels like "(Contract)" unless they remove them.
- Draft in plain text first. Build the .docx only after the person has seen the content.
- Write in plain language a 12th-grade reader understands. Do not use em-dashes. Follow any other writing rules the person has.

## Step 1: Gather inputs

Ask for, or find in the files they shared:

1. Past resume versions (.docx or .pdf). More versions are better, since each one may hold a stronger wording of the same bullet.
2. New experience since the last version: role, company, dates, what they built or led, and any numbers.
3. Target focus: the kind of role and industry the baseline should lean toward.
4. A Word template to copy the layout from: their best recent .docx, another file they like, or the sample at `${CLAUDE_PLUGIN_ROOT}/examples/resume-template.docx`. If none of these is available, use a clean one-column layout.
5. Findings from benchmark-role, if there are any. Use them to choose which true facts to lead with, never as facts about the person.
6. Page limit (one page by default) and contact details for the header.

Read every version. For PDFs, use `pdftotext`. For .docx files, use `pandoc`, or unzip the file and read `word/document.xml`.

## Step 2: Build a fact bank

Make a working list of every bullet from every version, grouped by role. If there is already a `fact-bank.md`, start from it. Do not show the list unless asked, but offer to save it at the end with resume-version-manager. For each bullet, record:

- the text
- which file it came from and that file's date
- the facts inside it: numbers, scope, tools and outcome

Then look for:

- **Conflicts:** the same result with different numbers or a different cause.
- **Best wording:** the most specific and complete phrasing of each achievement.
- **Unused strong material:** details that appear in only one version, such as a team size, a user count or a method. These can strengthen a thin bullet later.

## Step 3: Ask a few sharp questions

Before drafting, ask only what changes the content. This is usually 3 to 5 of these:

- What is the exact title for each new role? On any team they "led", were they the lead or one member?
- For a current job, what has shipped and what is still in progress? Finished work is past tense. Unfinished work is "Building" or "Redesigning".
- Are there any numbers for the new role yet?
- How should each conflict from Step 2 be settled?
- Are the city and email in the header still right?
- Which side projects should appear, and where?

## Step 4: Plan the structure

- **Section order:** if they have graduated or hold a full-time role, put Experience first and Education after. Students and recent graduates with little work history keep Education first.
- **Repeat roles:** if they left a job and came back to it, merge it into one entry with both date ranges, and mark it part-time if it was.
- **Bullet budget for one page:** 4 to 6 for the main recent role, 5 to 7 across all titles at an older main employer, 2 to 3 for side or part-time roles, 0 to 1 per school, and 3 to 4 lines of additional details.
- **Trim first:** coursework, clubs and class projects that newer work now covers.

## Step 5: Draft the content in plain text

For each role, choose the bullets that best fit the target focus, using the best wording from the fact bank.

- Start with a strong verb. Use present tense for ongoing work and past tense for finished work.
- Show what was done, how, and the result. Put the number near the end where it reads naturally.
- Keep one idea per bullet. Aim for one line or two full lines, never two lines with a short tail.
- If a company is not well known, add a few words in parentheses to say what it does.

Show the draft. Under it, list:

1. Choices they should check, such as conflicts you resolved and items you cut.
2. Any phrase that is your wording and not found in their old versions.

## Step 6: Build the .docx on their template

Copying their template keeps the fonts, spacing, section lines and bullet styles they already like. If a docx skill is available, use it for the file work.

1. Work on a copy. Never overwrite their original.
2. Unzip the copy. Word often splits one sentence into several runs, so read whole paragraphs, not single runs, when you look for text.
3. Find one example paragraph of each type: name, contact line, section header, company line, title line, bullet, education line and labeled line (such as "Skills: ...").
4. Rebuild the body by cloning those paragraphs and swapping in the new text. Keep each paragraph's `w:pPr` and each run's `w:rPr` as they were.
5. Remove `w14:paraId` and `w14:textId` from cloned paragraphs so the IDs do not repeat.
6. If section lines are drawn shapes, give each copy a unique `wp:docPr` id and check its position after any spacing change.
7. Highlight anything still unknown in yellow so the person sees it.
8. Zip it back up and confirm that the file opens.

With no template, build a simple layout: US Letter, 0.5 inch margins, one font at 10 to 11 pt, and bold section headers with a bottom border.

## Step 7: Check the layout

Turn the .docx into a PDF and measure it. Do not judge by eye alone.

```bash
soffice --headless --convert-to pdf resume.docx
python3 "${CLAUDE_SKILL_DIR}/scripts/line_fill.py" resume.pdf
```

If the path above was not filled in, the script is at `scripts/line_fill.py` inside this skill's folder. If LibreOffice (`soffice`) is missing, ask the person to save the file as a PDF from Word and share it. A PDF from Word is the better test anyway.

`line_fill.py` prints the page count and how full each bullet line is, from 0 to 1. Fix the text until:

- the page count is within the limit
- the last line of every two-line bullet is at least 0.85 full
- no bullet runs to a third line
- no last line is more than 0.98 full, because Word may wrap it where another program did not

To fill a short line, add a real detail from the fact bank, such as scope, method or a second result. To fix a spill, cut filler words. Never pad with claims you can't source. For a full layout pass, use polish-bullets.

## Step 8: Deliver

- Send the .docx, named like their other files.
- In a few lines, say what changed, which phrases are new wording to check, and what is still open.
- Ask them to open it once in Word, because line breaks can differ between programs.

## Next step

Suggest **hr-review** to see how the baseline reads to a recruiter. After that come resume-quantifier for missing numbers, tailor-resume for a specific posting, resume-ats-optimizer, polish-bullets for the final layout, and cover-letter.
