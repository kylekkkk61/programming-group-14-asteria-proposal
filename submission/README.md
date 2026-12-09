# Submission package

Everything inside `group_number_14/` goes into the zip; everything else in this folder is for us. The brief asks for the project report (PDF), the presentation slides (PDF), the Python code and `predictions.csv` in one folder, zipped as `group_number_14.zip`, with no datasets. One member submits for the group before **Thursday 10 December 2026, 12:00 UK time**. The pitch video is submitted separately: `group_number_14_pitch_video.mp4` in this folder (13 min 16 s, 1280×720, 34 MB; kept out of git and out of the zip).

## Contents of the zip

| File in `group_number_14/` | Status | Where it comes from |
|---|---|---|
| `group_14_pipeline.ipynb` | Ready | All code in order, executed, with explanations and figures; reproduces `predictions.csv` exactly |
| `requirements.txt` | Ready | Pinned package versions for the notebook |
| `predictions.csv` | Ready | Copy of `outputs/predictions/predictions.csv` (3,000 rows; columns `SK_ID_CURR`, `TARGET`; same order as the template) |
| `group14_technical_report.pdf` | Exported 3 Dec (group revision) | Word export of `editable/group14_technical_report.docx`; re-export after the group rewrite |
| `group14_pitch_slides.pdf` | Exported 2 Dec (pre-rewrite) | PowerPoint export of `editable/group14_pitch_slides.pptx`; re-export after the group rewrite |

File names must have no spaces and no personal names (Student Handbook).

**Editable files.** `editable/` holds the Word report and the PowerPoint deck behind the two PDFs. Edit these copies, then export them again as PDFs into `group_number_14/`. They stay outside `group_number_14/`, so they are not included in the zip.

All five files were checked against each other and against `outputs/` on 2–3 December: every number in the report, slides and notebook matches the saved results, the notebook was re-run from the raw data and reproduces `predictions.csv` byte for byte, and no file contains member names.

**Build the zip** (from this folder; leaves out the notebook's local output folder and macOS metadata):

```bash
zip -r -X group_number_14.zip group_number_14 -x 'group_number_14/notebook_outputs/*' '*.DS_Store'
unzip -l group_number_14.zip   # expect exactly the five files above, about 1.3 MB
```

## Remaining tasks

**Decisions first**

1. **AI-written code (WBS policy).** Section 6.4 of the Assessment Success Toolkit asks students to check with the module leader before using AI to write code. Confirm that the declared AI-written notebook is acceptable.
2. **Report and slide text.** Decided: the group rewrites the report, slide text and speaker notes in its own words; AI is used only for feedback and checking, as the declaration states. No in-text AI citations are needed once no AI-generated wording remains.

**Technical report (PDF)**

- Open the docx in Word, check page breaks, and remove personal information (File → Info → Inspect Document).
- The header shows the group only ("Group 14"), as the module requires; no names or student numbers.
- Formatting is already A4, Arial 11pt, 1.5 spacing, 2.54 cm margins, page numbers centred in the footer, Harvard references.
- Word count to declare: **969** (Word counts 924 words before the reference list, plus 45 words inside Figure 1). The WBS policy counts tables, figures, charts and their captions, so this includes the title, headings, body, captions, Table 1 and the words inside Figure 1. The reference list and appendices are excluded. Recount after the group rewrite.
- Export to PDF from Word (File → Save As → PDF, "Best for printing", which converts locally) and save it here as `group14_technical_report.pdf`, replacing the current export.

**Slides (PDF)**

- Open only in PowerPoint (the deck uses embedded fonts; Keynote and Google Slides replace them).
- Member names are already removed (the module only wants the group). Remove personal information (File → Info → Check for Issues → Inspect Presentation), export to PDF and check that the fonts look right in the PDF.
- Export with File → Export → PDF, "Best for printing", and save it here as `group14_pitch_slides.pdf`, replacing the current export.

**Pitch video (separate submission)**

- 10–15 minutes is a strict limit. The speaker notes are about 1,730 words, roughly 11.5–13.5 minutes at a normal pace; rehearse with a timer.
- Slides and presenter must both be visible; business attire.

**AI declaration**

- Completed on the automatic coversheet when the zip is uploaded: tick "AI used" and paste the group declaration from `AI_DECLARATION_DRAFT.md` (one statement for the whole submission).

**Final checks before upload**

- The zip contains exactly the five files above: no datasets, no `notebook_outputs/` folder, no `.DS_Store`.
- It is under 10 MB.
- After uploading, open the submitted file from the submission page and scroll through it to confirm it is the right version.

## Rules checked in the Student Handbook and the module page (1 December 2026)

**Submission (Group Assignment, 20% of the module).** Upload one ZIP file, under 50 MB, before **Thursday 10 December 2026, 12:00:00 UK time**. One agreed member submits; after that, nobody else in the group can submit. The submitter confirms the academic integrity declaration and "I declare that this work is being submitted on behalf of my group and is all our own, except where I have stated otherwise." A submission can be retracted and replaced before the deadline, not after.

**Coversheet fields** (generated automatically and attached to the front of the submission):

| Field | What to enter |
|---|---|
| Word Count | 969 (report: everything before the reference list, including Table 1, captions and words inside Figure 1) |
| Number of Pages | The page count of the exported report PDF |
| Question Attempted | Repayment Difficulty Prediction: Digital Lending Platform |
| Generative AI used? | Yes, then paste the declaration from `AI_DECLARATION_DRAFT.md` |

**Video Submission.** A separate item on the module's Assessment page with the same deadline (10 December, 12:00). Upload a video file under 10,000 MB.

**Peer Assessment.** Opens 10 December 12:00 and closes **17 December 2026, 12:00**. It changes 20% of each member's group mark, so every member must complete it.

**Late work.** 5 marks are deducted for each 24 hours late; group work is not eligible for extensions.

**Marking criteria used for this assignment.** Comprehension, Analysis, Critical Evaluation, Technical Capability and Presentation Skills. The module brief also confirms that a .py or .ipynb file is submitted without the data.

**Sources.** All external sources must be acknowledged (Harvard style). The report has a reference list; the slides now cite their sources and end with a References slide; the notebook cites the methods and laws it names and ends with a reference list.

## Building the zip

From this folder, once both PDFs are in `group_number_14/`:

```bash
zip -r group_number_14.zip group_number_14 -x '*/notebook_outputs/*' '*.DS_Store' '*/.ipynb_checkpoints/*'
unzip -l group_number_14.zip
```

## Re-running the notebook

Install `requirements.txt` and Jupyter, open the notebook from this folder and run all cells (about 17 minutes). It reads the data from `../../data/asteria_student_data`, writes to `notebook_outputs/` (ignored by Git and excluded from the zip) and stops if its predictions differ from `predictions.csv` here.

