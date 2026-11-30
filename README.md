# Asteria Finance: repayment-difficulty prediction (IB99Z0 Group 14)

We predict which loan applicants will have repayment difficulty and use the scores to rank Asteria Finance's limited manual-review capacity. The final model, Full CatBoost without personal attributes, finds 222 of 436 holdout difficulty cases when reviewing the top 20% of applicants, about 2.5 times as many as random review.

**New to the project? Read `docs/PROJECT_OVERVIEW.md` first.** It covers the assignment, every decision and its reasons, the results, the business strategy, what each member does next, and the data processing in plain language.

## Folders

| Folder | What is inside |
|---|---|
| `docs/` | Shared documents: project overview, personal-attribute audit with legal sources, revision history, AI use record |
| `contributions/` | One folder per member or role: the technical work summary (A+B), the C, D and E drafts, and members' own documents |
| `code/` | All Python: the pipeline, source modules, audit, verification and tests |
| `data/` | The course dataset, unchanged |
| `outputs/` | Everything the code produces: `RESULTS.md`, tables, figures, models, predictions, features, audit results and run records |

## Quick links

| I want to… | Open |
|---|---|
| Understand the whole project | `docs/PROJECT_OVERVIEW.md` |
| See the model results | `outputs/RESULTS.md` |
| Find a chart for the slides or report | `outputs/figures/` |
| Look up what a feature means | `outputs/tables/feature_dictionary.csv` |
| Get the submission predictions | `outputs/predictions/predictions.csv` |
| Prepare the final submission | `submission/README.md` |
| Run or check the code | `contributions/A_B_data_and_modelling/WORK_SUMMARY.md` |
| See why personal attributes are excluded | `docs/personal_attribute_audit.md` |

## Running the code

From the repository root, with Python 3.12:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python code/pipeline.py          # rebuild all outputs (about 10 minutes)
.venv/bin/python code/verify_outputs.py    # check the predictions reproduce exactly
```

More commands and details are in `contributions/A_B_data_and_modelling/WORK_SUMMARY.md`.

`submission/group_number_14/group_14_pipeline.ipynb` holds the same code as one notebook for the submission: every step from the raw tables to `predictions.csv`, the personal-attribute audit and the verification, in order, with explanations and figures. It is saved with its outputs. To re-run it, install Jupyter as well and run all cells from its folder (about 17 minutes); it writes to `notebook_outputs/` there and checks that its predictions equal the `predictions.csv` next to it. The submission checklist is in `submission/README.md`.

## Sending changes

Only the group lead uses Git. Download the repository ("Code → Download ZIP"), edit files, and send them back; they will be placed in your folder under `contributions/`. Do not edit numbers in `outputs/` by hand: if a result needs to change, ask for the code to be re-run.
