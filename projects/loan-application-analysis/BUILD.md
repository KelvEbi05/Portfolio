# Build and reproduction notes

## Files and grain

Each row is one application, identified by Loan_ID. A unique application ID does not establish a unique person. The training file has 614 rows and 13 columns, including Loan_Status; the test file has 367 rows and 12 columns, without an outcome label. IDs do not overlap, so the tables are appended rather than joined.

The dashboard's Applications table has 37 prepared source, category, derived and audit fields. It contains 24 DAX measures. DataQualityField is a disconnected list of predictor field names; Missing Values uses SELECTEDVALUE and SWITCH to sum the matching missingness flag in the active Applications context. No relationship or calendar is required for this report.

## Run the preparation

Use a Python environment with the dependencies in requirements.txt. This script only reads the supplied source files and writes a separate output folder.

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_data.py --source-dir "C:\YourLoanSources" --output-dir "C:\PowerBIData\loan-applications"
```

The source folder must contain the original two filenames. The output contains data/train_clean.csv, data/test_clean.csv, data/applications_clean.csv and aggregate analysis tables. Output rows, source hashes, missingness and training-derived IQR boundaries are recorded in analysis/metrics.json. Keep generated application files local; the project .gitignore excludes data/, prepared/ and model caches.

Open `powerbi/Loan Application Analysis.pbip` in Power BI Desktop with PBIP, PBIR and TMDL support. The published Applications partition reads `C:\PowerBIData\loan-applications\data\applications_clean.csv`. If using another location, change File.Contents in the Applications Power Query partition. Select Refresh, confirm the checks below and save. The working report's personal source path has been replaced only in this published copy.

## Cleaning policy

| Item | Treatment and reason |
|---|---|
| IDs and duplicates | Require nonmissing unique Loan_ID values, no exact duplicate rows and no cross-file ID overlap |
| Text | Trim surrounding whitespace and treat empty strings as missing |
| Missing categories | Use Unknown for Gender, Married, Dependents, Education, Self_Employed and Property_Area; retain the original missingness flag |
| Missing numeric values | Preserve nulls; do not substitute zero or an estimated value for descriptive summaries |
| Credit history | Preserve observed 0/1 codes and nulls; never infer the code from Loan_Status |
| Outcome | Train Y becomes Approved and N becomes Not approved; Test is Unlabelled, never pending or rejected |
| Dependents | Retain 3+ as an open-ended category, not an exact count of three |
| Income | Validate nonnegative applicant and coapplicant income; TotalIncome is their sum in source units |
| Loan amount and term | Validate observed positive values; do not assume currency, scaling or term units |
| Outliers | Keep all values and add a review flag for applicant income, coapplicant income or loan amount outside training-derived 1.5-IQR fences; terms are excluded because training term IQR is zero |
| Bands | Use fixed exploratory income and loan-amount bands for display; these are not eligibility thresholds |

Training has 149 missing predictor cells across 134 applications. Test has 84 across 78 applications. The absence of all 367 test outcomes is intentional label availability and is excluded from predictor-missingness counts. There are 77 training and 29 test applications flagged by the continuous-field IQR rule; a flag does not prove an error or indicate lending risk.

## KPI contracts and interactions

- Applications counts application rows in the current context.
- Labelled Applications counts Train rows; Unlabelled Applications counts Test rows.
- Approval Rate uses approved labelled applications divided by all labelled applications. Direct Outcome/Loan_Status filters are removed for this measure's numerator and denominator; other profile and Dataset filters remain.
- Observed Loan Amounts and Observed Loan Coverage disclose the denominator for amount summaries. Missing loan amounts remain missing rather than becoming zero.
- Incomplete Application Rate counts applications missing at least one original predictor divided by applications. The IQR review count is a data review measure, not a risk score.
- Page dropdowns filter Dataset, Property Area and Education. Native page navigation changes report pages. Screenshots are static; interactivity is available in the local Power BI project.

## Acceptance checks

| Check | Expected result before profile filters |
|---|---|
| Total applications | 981 |
| Labelled / unlabelled | 614 / 367 |
| Approved / not approved | 422 / 192 |
| Labelled approval rate | 422 / 614 = 68.7296% |
| Test-only approval rate | Blank, not 0% |
| Missing credit-history / loan amounts | 79 / 27 |
| Missing predictor cells / incomplete applications | 233 / 212 |
| Complete applications | 769 |
| IQR review applications | 106 |
| Train observed loan count / median | 592 / 128 |
| Test observed loan count / median | 362 / 125 |
| Combined observed median loan / median total income | 126 / 5,314 |

The original build reconciled source numeric values and nulls by Loan_ID, verified source SHA-256 hashes remained unchanged, and executed live DAX checks against these controls. Segment approval counts reconcile to the labelled total. Exported pages were inspected for clipped text, table rows, category labels and legends. The final loan-band visual is a two-column native table showing full bands and application counts.

## Visual specification

The supplied Quixotic reference informed the visual hierarchy rather than the business metrics. Palette: emerald #118757, dark green #173B2E, pale green #DCEEE3, grey #F2F3F2 and white. Segoe UI typography, rounded white panels, an emerald primary KPI, a slim icon rail and top navigation establish consistency across five pages. Twenty-five added original SVG outline icons are embedded locally, with additional navigation motifs in the background SVGs. They do not rely on external image URLs. The side-rail motifs are decorative; the top native page navigator and dropdowns provide interaction.

Counts use whole numbers and separators, rates one decimal, and monetary/income figures retain source-unit labels. The table rows were tightened so all summary groups remain visible. Chart colours distinguish categories without changing the underlying data.

## Scope and next analytical step

No predictor is fitted here. A later modelling stage would split labelled data before fitting imputation or scaling, use fitting-fold-only preprocessing, evaluate on held-out labels and report class-sensitive performance and calibration. The unlabelled Test sample must not supply outcome labels or drive model selection. Recorded approval labels are not repayment/default labels.

## Publication boundary

The repository includes final report/model definitions, original icon assets, a preparation script, aggregate EDA outputs, EDA figures and five static screenshots. It excludes applicant-level CSVs, local caches, PBIX backups and credentials. Refreshing requires the matching source files. The supplied dataset's provenance and redistribution licence were not established, so source data is not redistributed. The working project remains in its original location.
