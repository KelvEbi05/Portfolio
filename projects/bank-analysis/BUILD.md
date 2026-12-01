# Bank Analysis build notes

## Scope and record grain

Five source tables represent accounts, branches, customers, loans and transaction events. The report contains Overview, Transactions, Accounts & customers, Loans and Branches pages. A transaction date calendar supports transaction trends. Account and loan balances/statuses are undated snapshots and must not be presented as a historical balance series.

## Reproduction

1. Download this project folder with its `powerbi` subfolder intact.
2. Open `powerbi/Bank Analysis.pbip` in a Power BI Desktop version supporting PBIP, PBIR and TMDL.
3. Supply the matching `accounts.csv`, `branches.csv`, `customers.csv`, `loans.csv` and `transactions.csv` locally. The published model expects `C:\PowerBIData\bank`. Change the five `File.Contents` expressions if you use another folder.
4. Refresh and validate row counts, relationships, totals and report filters before interpreting the result.

## Modelling and DAX

Customers and branches filter accounts and loans. Accounts filter transaction events. Keep status-specific measures separate, calculate distinct customers and use DIVIDE for rate calculations. The saved DAX reference documents exact implementation rather than invented business definitions. The detail status filter is scoped separately from overview measures.

## Visual design

The banking dashboard adapts the supplied Coinest reference with forest green, mint, lime, rounded visual containers and page navigation. Lucide icons are embedded as SVGs. The original Lucide license is included in `powerbi/Lucide-LICENSE.txt`.

## Interpretation and checks

- Reconcile completed, failed and pending transaction counts with total transactions.
- Keep transfers separate when direction cannot be identified.
- Treat negative balances as a review population, not proof of an error.
- Define decided-loan defaulted share as defaulted divided by approved plus defaulted.
- Do not describe recorded loan amount as outstanding principal or realised loss.
- Source amounts have no confirmed currency.
- Original source files and caches are excluded. The portfolio copy replaces personal source paths with generic local paths.

## Publication boundary

Project definitions, measures, theme, icon assets and five static report screenshots are included. The screenshots were exported from the saved report in Power BI Desktop and cropped to the report canvas. They include the transaction rows visible in the report tables. Source CSV files, customer contact details, local caches, credentials and PBIX backups are excluded. The working project in the original workspace is unchanged.
