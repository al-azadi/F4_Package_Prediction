# F4 Package Delivery Time Prediction — Version 3

This is a submission-generation project for the F4 challenge. It is designed for Windows and a 16 GB RAM computer. It does **not** include the large competition CSVs; use the original files supplied by the organizer.

## 1. Folder setup
Put these exact files in `data/raw/`:

- `train_202608_0920.csv`
- `test_202609.csv`

Do not rename their columns. The organizer's `score.py` is already included in `tools/score.py`.

## 2. Install (Windows)
Use Python 3.11 64-bit. Open PowerShell in this project folder:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in the same window:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Or double-click `setup_windows.bat`.

## 3. Run validation first

```powershell
python main.py validate
```

This fits an out-of-time model, estimates provider offsets on a separate calibration period, and scores on a later evaluation period. It writes:

- `outputs/validation_truth.csv`
- `outputs/validation_predictions_raw.csv`
- `outputs/validation_predictions_calibrated.csv`
- `models/provider_offsets.json`
- `models/lightgbm_model.txt`

Run the organizer's scoring script on the calibrated evaluation predictions:

```powershell
python tools/score.py --truth outputs/validation_truth.csv --pred outputs/validation_predictions_calibrated.csv
```

The validation window is older than the competition test window. Also, the supplied training data may omit slow packages from the most recent payment dates because labels were collected later. Treat local scores as estimates, not a guarantee of the hidden test score.

## 4. Generate the submission CSV

```powershell
python main.py submit
```

This automatically runs validation first if no provider calibration file exists, then trains the final model and predicts the test set. Output:

`outputs/submission.csv`

The file contains exactly two columns: `pkg_no,pred_hours`. The program checks row count, unique IDs, matching test IDs, finite values, and positive predictions. **Do not edit or sort the file manually unless the organizer specifically asks you to.**

You can also run `python main.py predict` after a successful validation.

## 5. Important modelling choices

- Individual-package features use only fields available at `issue_time`. All 43 downstream timestamps are excluded.
- High-cardinality `shpp_post_no` is excluded.
- Unknown test categories are handled as missing values.
- A separate calibration period estimates provider-specific additive offsets.
- Final fitting excludes payment cohorts on/after 2026-09-01 to reduce right-censoring bias in the supplied labels. This is a deliberate conservative choice; do not change it without comparing validation results.
- The strict score A is the ranking metric, so provider-level on-time and severe-late constraints matter.

## 6. If memory runs out
Close browsers and other large applications, restart the computer, then run again. Do not launch multiple training processes. If it still fails, send the full error message; do not randomly change the CSV columns or remove target rows. The project uses six CPU threads and reduced LightGBM bins for memory control.

## 7. Report
Use `docs/submission_report_template.md` as a starting point. Fill it with your actual validation results. The official PDF must be no more than 10 pages and must include the organizer's Work Explanation Form as pages 1–2. Never invent scores or claim an experiment you did not run.
