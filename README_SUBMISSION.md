# F4 Submission Package — Start Here

This archive combines the F4 prediction source code, reproducibility instructions, report preparation material, AI collaboration-log preparation material, and a summary of the official competition requirements.

## Required portal fields

1. **Programme report:** final PDF, normally <=10 pages. Its first two pages must be the official Work Explanation Form. Use the organizer's downloadable DOCX/MD template; the included report files are drafting aids, not substitutes for the official template.
2. **AI Collaboration Log:** complete the organizer's official DOCX/MD template. The included file is a preparation aid. Disclose actual tool/model use, who did what, how outputs were checked, and costs. Do not invent usage or costs.
3. **F4 test set prediction results:** upload the generated `outputs/submission.csv`, not this ZIP. It must contain exactly `pkg_no,pred_hours`, one positive prediction per test package.
4. **Code (compression package / code warehouse):** upload this ZIP directly if it is <=500 MB. If using a link, it must open without login, have view/download permission, include an extraction code, and remain accessible through 2026-12-25.

## Run the project

Place the complete original organizer files in `data/raw/`:

- `train_202608_0920.csv`
- `test_202609.csv`

Install requirements and run from this directory:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py validate
python main.py submit
```

The `submit` command runs validation first if calibration is absent, then trains the final model and writes `outputs/submission.csv`. Check the output and do not edit the package IDs manually.

## Critical

The archive does not include the organizer's large training/test data, an actual generated submission CSV, or a measured competition score. These require running the code locally with the complete original data. The code must be run and checked before this can be considered a complete submission. The project is not a guarantee of competitive ranking.
