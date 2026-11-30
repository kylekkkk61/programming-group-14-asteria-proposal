# Submission package

Everything inside `group_number_14/` goes into the zip; everything else in this folder is for us. The brief asks for the project report (PDF), the presentation slides (PDF), the Python code and `predictions.csv` in one folder, zipped as `group_number_14.zip`, with no datasets. One member submits for the group before **Thursday 10 December 2026, 12:00 UK time**. The pitch video is submitted separately; instructions will be announced.

## Contents of the zip

| File in `group_number_14/` | Status | Where it comes from |
|---|---|---|
| `group_14_pipeline.ipynb` | Ready | All code in order, executed, with explanations and figures; reproduces `predictions.csv` exactly |
| `requirements.txt` | Ready | Pinned package versions for the notebook |
| `predictions.csv` | Ready | Copy of `outputs/predictions/predictions.csv` (3,000 rows; columns `SK_ID_CURR`, `TARGET`; same order as the template) |
| `group14_technical_report.pdf` | **To do** | Export from `contributions/E_technical_report/technical_report.docx` in Word |
| `group14_pitch_slides.pdf` | **To do** | Export from `contributions/F_G_presentation/Asteria_Pitch_Group14.pptx` in PowerPoint |

File names must have no spaces and no personal names (Student Handbook).

## Remaining tasks

**Decisions first**

1. **ID in the report header.** The Handbook asks for "your ID number in the header on every page". The report header now says "Group 14". Confirm whether the module wants the group number or student numbers.
2. **Names on the title slide.** The Handbook says not to include names anywhere because marking is anonymous, but our title slide lists all seven members. The video will show the presenters anyway. Either keep the names for the recorded pitch and remove them from the PDF we submit, or check with the module leader.
3. **AI-generated text in the submitted files.** The Handbook says AI-generated content included in a submission must be cited in the text, e.g. "(ChatGPT, 2026a)", and listed in the references with tool, version and date. Agree how we disclose the AI-assisted code, report edits and slide text (see `AI_DECLARATION_DRAFT.md`) before exporting the PDFs.

**Technical report (PDF)**

- Open the docx in Word, check page breaks, and remove personal information (File → Info → Inspect Document).
- Formatting is already A4, Arial 11pt, 1.5 spacing, 2.54 cm margins, page numbers centred in the footer, Harvard references.
- Word count to declare: **990**. The WBS policy counts tables, figures, charts and their captions, so this includes the title, headings, body, captions, Table 1 and the words inside Figures 1 and 2. The reference list is excluded.
- Export to PDF from Word and save it here as `group14_technical_report.pdf`.

**Slides (PDF)**

- Open only in PowerPoint (the deck uses embedded fonts; Keynote and Google Slides replace them).
- Apply decision 2, remove personal information (File → Info → Check for Issues → Inspect Presentation), export to PDF and check that the fonts look right in the PDF.
- Save it here as `group14_pitch_slides.pdf`.

**Pitch video (separate submission)**

- 10–15 minutes is a strict limit. The speaker notes are about 1,730 words, roughly 11.5–13.5 minutes at a normal pace; rehearse with a timer.
- Slides and presenter must both be visible; business attire.

**AI declaration**

- Completed on the automatic coversheet when the zip is uploaded: tick "AI used" and describe which tool, why, what for, and where generated content is used. Draft: `AI_DECLARATION_DRAFT.md`.

**Final checks before upload**

- The zip contains exactly the five files above: no datasets, no `notebook_outputs/` folder, no `.DS_Store`.
- It is under 10 MB.
- After uploading, open the submitted file from the submission page and scroll through it to confirm it is the right version.

## Building the zip

From this folder, once both PDFs are in `group_number_14/`:

```bash
zip -r group_number_14.zip group_number_14 -x '*/notebook_outputs/*' '*.DS_Store' '*/.ipynb_checkpoints/*'
unzip -l group_number_14.zip
```

## Re-running the notebook

Install `requirements.txt` and Jupyter, open the notebook from this folder and run all cells (about 17 minutes). It reads the data from `../../data/asteria_student_data`, writes to `notebook_outputs/` (ignored by Git and excluded from the zip) and stops if its predictions differ from `predictions.csv` here.

