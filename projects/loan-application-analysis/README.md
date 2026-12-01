# Loan Application Analysis | Power BI

I prepared two loan application datasets and built a five-page Power BI report to explore recorded approval outcomes, applicant profiles, requested loan amounts and data quality. The project combines Python cleaning and exploratory analysis with Power Query, 24 DAX measures, interactive slicers and an emerald-and-white interface.

![Loan Application Analysis overview](images/overview.png)

## The problem

Loan operations and analytics teams need a consistent view of application profiles and observed approval patterns. The supplied files separate applications with known outcomes from an unlabelled sample. Combining them without clear definitions would distort approval rates and hide missing source information.

My objective was to make those differences visible: explain the labelled sample, compare applicant groups, quantify missing fields and prepare a reliable reporting foundation for later modelling. This report describes the supplied data; it does not make lending decisions or predict repayment.

## What I built

| Report page | Business questions | Main visuals |
|---|---|---|
| Overview | How many applications have known outcomes, and how much source data is incomplete? | Label availability and completeness KPIs, approval rates by property area, outcome mix and sample summary |
| Applicants | How does the applicant mix vary by property area and education? | Application volumes, education mix and a count-and-rate table |
| Income & loans | What are typical incomes and loan requests, and how complete are the amounts? | Median cards, income-band distribution, a readable loan-band count table and amount coverage |
| Credit | How do recorded outcomes differ across credit-history codes, including unknown codes? | Approval-rate comparison, code mix and labelled outcome counts |
| Data quality | Which fields need completion, and how do the two samples compare? | Missingness ranking, completeness mix, review counts and sample-level comparisons |

## Findings

- **981 applications:** 614 labelled training records and 367 unlabelled test records. The files have no overlapping Loan_ID values and no exact duplicate rows.
- **68.7% approval in the labelled sample:** 422 approved and 192 not approved. The 367 test records are excluded from this rate, and selecting Test returns a blank approval rate.
- **212 applications have missing source fields:** 134 in Train and 78 in Test, or 21.6% overall. Across both files, 79 credit-history values and 27 loan amounts are missing.
- **Recorded credit-history codes show a strong association with approval:** 378 of 475 applications with code 1 were approved (79.6%), compared with 7 of 89 with code 0 (7.9%). The 50 unknown-code training records remain a separate group, with 37 approvals (74.0%). The business meaning of the codes needs confirmation.
- **Income is right-skewed:** training applicant income has a mean of 5,403.46 and median of 3,812.50 source units. The report uses medians alongside distribution views so large values do not define the typical application.
- **Amounts are incomplete:** training loan amounts are observed for 592 of 614 applications, with a median of 128 source units. The combined observed median is 126; these are recorded amounts, not disbursements or outstanding principal.

These are descriptive sample findings, not causal effects, credit-risk scores or evidence of repayment performance. Group comparisons should be read with their sample sizes; [segment results](analysis/approval_segments.csv) also include Wilson 95% intervals and flags for groups below 30 records.

## How I approached the work

1. **Profile and validate.** Check application grain, unique keys, duplicate rows, ID overlap, types, category domains and missingness separately for Train and Test.
2. **Clean without inventing information.** Trim text, enforce numeric types, retain the open-ended 3+ dependent category, replace missing categorical values with Unknown and retain missing numeric values as nulls. Preserve source-missingness flags.
3. **Explore the data.** Compare outcome counts, approval rates by segment, income and loan distributions, completeness and train/test composition. Flag continuous-field values beyond training-derived 1.5-IQR fences for review; retain every application and observed value.
4. **Model for reporting.** Append the files at application grain. Keep unlabelled outcomes explicit. Use a disconnected field list to drive a missingness chart without introducing a false relationship.
5. **Build and refine.** Adapt the supplied Quixotic design reference into native Power BI visuals, with rounded white panels, a pale grey canvas, emerald hero cards and top page navigation. Embed 25 original outline icons. Remove clipped captions, show complete table rows and replace a cramped loan-band chart with a concise table.
6. **Reconcile and inspect.** Compare source and prepared values by Loan_ID, reconcile Python totals with live DAX queries, check Test-only approval behavior, and visually inspect exported report pages.

## Report gallery

These are static exports of the final saved Power BI report. Open the project locally to use its slicers and page navigation.

### Applicants

![Applicant profiles and education mix](images/applicants.png)

### Income & loans

![Income distribution, loan-band counts and observed amount coverage](images/income-loans.png)

### Credit

![Recorded credit-history codes and labelled approval outcomes](images/credit.png)

### Data quality

![Missing source fields, completeness and sample comparison](images/data-quality.png)

## Explore and reproduce

- [Power BI Project](powerbi/Loan%20Application%20Analysis.pbip)
- [Build instructions, model and validation](BUILD.md)
- [All 24 saved DAX measures](DAX.md)
- [Reproducible Python preparation script](scripts/prepare_data.py)
- [Data dictionary](analysis/data_dictionary.csv)
- [Aggregate EDA outputs](analysis/)
- [EDA charts](eda-charts/)

Supply your own copies of `train_u6lujuX_CVtuZ9i.csv` and `test_Y3wMUE5_7gLdaTN.csv` to refresh the report. Source and prepared application-level CSVs, model caches and PBIX files are not included. No public Power BI Service report is linked.

## Interpretation limits

The supplied files do not document currency, loan-amount scaling, the income period or the business definition of credit-history codes. Figures retain source units. There are no application dates, lender branches, interest rates, existing debt, repayment records or default outcomes. Consequently, the report does not claim time trends, affordability, profitability, default losses or forecast accuracy. Demographic comparisons serve descriptive investigation, not automated selection rules. No machine learning model has been trained or deployed.
