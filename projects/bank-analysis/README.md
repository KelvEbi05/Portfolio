# Bank Analysis | Power BI portfolio project

This five-page banking report connects transaction activity with account and loan snapshots. It answers three practical questions: where transaction service breaks down, where balances and defaulted loan amounts concentrate, and how branch performance compares.

## Report walkthrough

| Page | Question | Main visuals |
|---|---|---|
| Overview | What completed, and how much identifiable cash moved? | Balance card, completion KPIs, monthly deposit and outflow chart, outflow mix and recent transactions |
| Transactions | Which transaction types have the highest failure rates? | Monthly status volumes, failure-rate ranking and a detail table with its own status filter |
| Accounts & customers | Where are balances concentrated and how common are negative balances? | Balance by account type, holders by age band and a branch matrix |
| Loans | Which branches hold the largest recorded amounts on defaulted loans? | Loan status mix, defaulted amount ranking and a branch matrix |
| Branches | How do branches compare on activity, balances and loan status? | Completed amount and balance rankings, completion and defaulted shares, and a scorecard |

## Report screenshots

The five saved report pages are shown below. These are static captures exported from Power BI Desktop; use the project files to explore the report interactively.

### Overview

![Bank Analysis overview: balances, completion and cash movement](images/overview.png)

### Transactions

![Transaction analysis: completion, failures, pending activity and detail](images/transactions.png)

### Accounts & customers

![Account and customer analysis: balances, account holders and negative balances](images/accounts-customers.png)

### Loans

![Loan analysis: status mix, defaulted amounts and branch comparisons](images/loans.png)

### Branches

![Branch analysis: completed amounts, balances and branch scorecard](images/branches.png)

## How I built the report

1. **Profile the source.** Check the grain and keys across accounts, branches, customers, loans and transactions. Confirm that transaction account keys resolve and the recorded customer matches the account owner. Exclude customer names, addresses, phone numbers and emails from the report model.
2. **Model the relationships.** Branches and customers filter accounts and loans. Accounts filter transactions. A dedicated calendar filters transactions by transaction date. The original project already used integer keys consistently, so the report keeps them. Monetary amounts use fixed decimal types.
3. **Define the measures.** Separate counts and completed amounts from pending and failed activity. Count customers distinctly. Compute rate denominators in the selected branch, date and type context. Keep the transaction status slicer scoped to the detail table. Divide defaulted loans by approved plus defaulted for the decided-loan measure.
4. **Design the report.** Translate the supplied Coinest reference into native Power BI visuals. Use a mint navigation rail, a forest-green hero card, pale surfaces with rounded borders, and lime accents. Place trends in the center, a mix or comparison on the right, and detail below. Use the same hierarchy on all five pages.
5. **Reconcile.** Compare report totals and category breakdowns with independent calculations from the source CSVs. Inspect the report in Power BI Desktop, check the filter paths, and verify that the dated visuals and undated snapshots respond to the appropriate controls.

## What the data showed

- **33.1% completion.** The 10,000 transaction records split into 3,306 completed, 3,347 failed and 3,347 pending.
- **1,155.49M net identified outflow.** Completed deposits totaled 836.24M and completed withdrawals plus bill payments totaled 1,991.73M. Transfers are a separate 1,197.66M because their direction is unavailable.
- **21 negative account balances.** The 700 accounts belong to 370 distinct customers. The negative balances are a review population and should be interpreted against account terms.
- **44.3% defaulted share among decided loan records.** There are 89 defaulted records and 112 approved records, with 99 pending. Defaulted records carry 218.06M in recorded loan amount.
- **Calabar leads completed amount.** Its linked accounts account for 440.95M in completed transaction amount over the available transaction history.

Amounts use the source units because the CSVs have no currency field. Account balances and loan status are undated snapshots. Transaction branch reflects the linked account's branch. The loan data does not establish outstanding principal, credit losses or disbursements.

## Reproduce the report

Page headers and primary KPI cards use [Lucide outline icons](https://lucide.dev/icons), recolored for the banking theme and embedded as local SVG assets. The project includes the Lucide license notice.

Open the Power BI Project in Power BI Desktop. Connect the model to the five corresponding CSVs, then refresh. Use the Coinest theme for the palette and typography. The project combines PBIR report definitions and a TMDL semantic model. Source CSVs and the local model cache are excluded. Screenshots include the transaction rows visible on the report pages.


## Project files

- [Open the Power BI Project](powerbi/Bank%20Analysis.pbip)
- [All saved DAX measures](DAX.md)
- [Build and reproduction notes](BUILD.md)

The findings above were recorded during the original dashboard build. The source CSVs are not included in this repository, so refreshing requires the corresponding source files. No public Power BI Service report has been linked.
