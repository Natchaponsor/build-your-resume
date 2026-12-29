---
name: polish-bullets
description: Tighten resume bullet wording and fix the layout, so every two-line bullet fills its second line, nothing spills onto a third line and the page count stays the same. Use when someone says "polish my bullets", "polish my resume", "tighten my resume", "clean up the wording", "shorten my bullets", "proofread my resume", "fix the spacing", "fix the formatting", "make it fit on one page", "this bullet is too long" or "my resume spills onto a second page". It changes wording and fit, not the facts or which job the resume targets.
user-invocable: false
---

# Polish Bullets

Make each bullet shorter, clearer and well fitted to its lines. The content is already chosen. This is the last pass before the resume goes out.

## Ground rules

- Never invent a metric, title, tool or outcome. Reword, reorder and trim only. If a bullet needs a fact to be strong, ask for it.
- A short second line is not a reason to make something up. Fill it with a real detail, or trim the bullet to one line.
- Fix the fit with words. Do not change the font size, margins or line spacing unless the person asks.
- Keep the same page count, and never change the original file. Work on a copy.
- Write in plain language a 12th-grade reader understands. Do not use em-dashes.

## Step 1: Measure first

Turn the .docx into a PDF, then run the line checker. The script belongs to the rebuild-resume skill in this same set.

```bash
soffice --headless --convert-to pdf resume.docx
python3 "${CLAUDE_PLUGIN_ROOT}/skills/rebuild-resume/scripts/line_fill.py" resume.pdf
```

- **If the path above was not filled in** (for example in claude.ai or Gemini), look for `../rebuild-resume/scripts/line_fill.py` next to this skill's folder.
- **If the script is not there**, the rebuild-resume skill is not installed. Say so, render the PDF pages as images and check the bullets by eye. Tell the person that the fit was not measured.
- **If LibreOffice (`soffice`) is missing**, ask the person to save the file as a PDF from Word and share it.
- **If they only have a PDF or text**, tighten the wording, and say that the line fit can only be checked in their Word file.

Write down the starting page count and every flagged bullet.

## Step 2: Tighten the wording

For each bullet:

1. Start with a clear verb. Cut "responsible for", "helped to" and "worked on" when the resume shows what the person actually did. If their part is unclear, ask. Do not upgrade "helped" to "led".
2. Cut filler: "various", "successfully", "in order to", "a number of".
3. Keep one idea per bullet: the action, how it was done and the result.
4. Do not start two bullets in a row with the same verb.
5. Leave good bullets alone.

## Step 3: Fix the fit

| Flag from the script | What to do |
|---|---|
| Three or more lines | Cut filler, then the weakest detail, until it fits on two lines |
| Short last line | Add a real detail from the resume or an older version, or trim to one line |
| Very full last line | Cut a word or two, so that Word does not wrap it |

The targets are a last line between 0.85 and 0.98 full on two-line bullets, and no bullet over two lines. A one-line bullet can be any length up to 0.98.

Details to fill a line may come only from the resume, older versions the person shared, or their answers. If there is no real detail to add, trim to one line.

## Step 4: Measure again

Put the new text in a copy of the .docx, keeping the paragraph and bullet styles. Convert it, run the script and repeat until there are no flags. After 4 rounds, stop and list what is left.

Then check that:

- the page count matches the one from Step 1
- every number, title, date and employer matches the original

## Step 5: Deliver

- Send the new .docx.
- Show a before and after table of the bullets that changed.
- Show the script's page count and flag count, before and after.
- List anything you need from the person, such as a missing number.
- Ask them to open the file once in Word, because line breaks can differ between programs.

## Next step

If there is a job posting, suggest **cover-letter**. If the content itself is weak for the job, go back to **tailor-resume**. For a last outside look, run **hr-review**.
