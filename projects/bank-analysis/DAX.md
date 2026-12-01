# DAX measure reference

Extracted from the saved TMDL model. Definitions retain their original filter semantics.

## Account Count

Table: `Accounts`

```dax
COUNTROWS ( Accounts )
```

## Account Balance

Table: `Accounts`

```dax
SUM ( Accounts[balance] )
```

## Average Account Balance

Table: `Accounts`

```dax
DIVIDE ( [Account Balance], [Account Count] )
```

## Current and Savings Balance

Table: `Accounts`

```dax
CALCULATE ( [Account Balance], KEEPFILTERS ( Accounts[account_type] IN { "Current", "Savings" } ) )
```

## Account Holders

Table: `Accounts`

```dax
DISTINCTCOUNT ( Accounts[customer_id] )
```

## Accounts per Holder

Table: `Accounts`

```dax
DIVIDE ( [Account Count], [Account Holders] )
```

## Negative Balance Accounts

Table: `Accounts`

```dax
CALCULATE ( [Account Count], KEEPFILTERS ( Accounts[balance] < 0 ) )
```

## Negative Balance Share

Table: `Accounts`

```dax
DIVIDE ( [Negative Balance Accounts], [Account Count] )
```

## Negative Balance Amount

Table: `Accounts`

```dax
CALCULATE ( [Account Balance], KEEPFILTERS ( Accounts[balance] < 0 ) )
```

## Branch Count

Table: `branches`

```dax
COUNTROWS ( Branches )
```

## Branch Share of Completed Amount

Table: `branches`

```dax
DIVIDE ( [Completed Transaction Amount], CALCULATE ( [Completed Transaction Amount], ALLSELECTED ( Branches ) ) )
```

## Customers in Registry

Table: `customers`

```dax
COUNTROWS ( Customers )
```

## Loan Count

Table: `loans`

```dax
COUNTROWS ( Loans )
```

## Recorded Loan Amount

Table: `loans`

```dax
SUM ( Loans[loan_amount] )
```

## Borrowers

Table: `loans`

```dax
DISTINCTCOUNT ( Loans[customer_id] )
```

## Approved Loans

Table: `loans`

```dax
CALCULATE ( [Loan Count], KEEPFILTERS ( Loans[loan_status] = "Approved" ) )
```

## Pending Loans

Table: `loans`

```dax
CALCULATE ( [Loan Count], KEEPFILTERS ( Loans[loan_status] = "Pending" ) )
```

## Defaulted Loans

Table: `loans`

```dax
CALCULATE ( [Loan Count], KEEPFILTERS ( Loans[loan_status] = "Defaulted" ) )
```

## Defaulted Share of All Records

Table: `loans`

```dax
DIVIDE ( [Defaulted Loans], [Loan Count] )
```

## Defaulted Share of Decided Loans

Table: `loans`

```dax
DIVIDE ( [Defaulted Loans], [Approved Loans] + [Defaulted Loans] )
```

## Defaulted Recorded Amount

Table: `loans`

```dax
CALCULATE ( [Recorded Loan Amount], KEEPFILTERS ( Loans[loan_status] = "Defaulted" ) )
```

## Amount Weighted Interest Rate

Table: `loans`

```dax
DIVIDE ( SUMX ( Loans, Loans[loan_amount] * Loans[interest_rate] ), [Recorded Loan Amount] * 100 )
```

## Transaction Count

Table: `transactions`

```dax
COUNTROWS ( Transactions )
```

## Recorded Transaction Amount

Table: `transactions`

```dax
SUM ( Transactions[amount] )
```

## Completed Transactions

Table: `transactions`

```dax
CALCULATE ( [Transaction Count], KEEPFILTERS ( Transactions[status] = "Completed" ) )
```

## Failed Transactions

Table: `transactions`

```dax
CALCULATE ( [Transaction Count], KEEPFILTERS ( Transactions[status] = "Failed" ) )
```

## Pending Transactions

Table: `transactions`

```dax
CALCULATE ( [Transaction Count], KEEPFILTERS ( Transactions[status] = "Pending" ) )
```

## Completion Rate

Table: `transactions`

```dax
DIVIDE ( [Completed Transactions], [Transaction Count] )
```

## Failure Rate

Table: `transactions`

```dax
DIVIDE ( [Failed Transactions], [Transaction Count] )
```

## Pending Rate

Table: `transactions`

```dax
DIVIDE ( [Pending Transactions], [Transaction Count] )
```

## Completed Transaction Amount

Table: `transactions`

```dax
CALCULATE ( [Recorded Transaction Amount], KEEPFILTERS ( Transactions[status] = "Completed" ) )
```

## Completed Deposits

Table: `transactions`

```dax
CALCULATE ( [Completed Transaction Amount], KEEPFILTERS ( Transactions[transaction_type] = "Deposit" ) )
```

## Completed Withdrawals

Table: `transactions`

```dax
CALCULATE ( [Completed Transaction Amount], KEEPFILTERS ( Transactions[transaction_type] = "Withdrawal" ) )
```

## Completed Bill Payments

Table: `transactions`

```dax
CALCULATE ( [Completed Transaction Amount], KEEPFILTERS ( Transactions[transaction_type] = "Bill Payment" ) )
```

## Completed Transfers

Table: `transactions`

```dax
CALCULATE ( [Completed Transaction Amount], KEEPFILTERS ( Transactions[transaction_type] = "Transfer" ) )
```

## Identified Outflows

Table: `transactions`

```dax
IF ( NOT ISBLANK ( [Completed Withdrawals] ) || NOT ISBLANK ( [Completed Bill Payments] ), [Completed Withdrawals] + [Completed Bill Payments] )
```

## Outflows Below Zero

Table: `transactions`

```dax
- [Identified Outflows]
```

## Identified Net Flow

Table: `transactions`

```dax
IF ( NOT ISBLANK ( [Completed Deposits] ) || NOT ISBLANK ( [Identified Outflows] ), [Completed Deposits] - [Identified Outflows] )
```

## Average Completed Amount

Table: `transactions`

```dax
DIVIDE ( [Completed Transaction Amount], [Completed Transactions] )
```

## Customers with Completed Transactions

Table: `transactions`

```dax
CALCULATE ( DISTINCTCOUNT ( Transactions[customer_id] ), KEEPFILTERS ( Transactions[status] = "Completed" ) )
```

## Completed Outflow by Type

Table: `transactions`

```dax
CALCULATE ( [Completed Transaction Amount], KEEPFILTERS ( Transactions[transaction_type] IN { "Withdrawal", "Bill Payment" } ) )
```

## Transaction Status Color

Table: `transactions`

```dax
SWITCH ( SELECTEDVALUE ( Transactions[status] ), "Completed", "#235746", "Pending", "#805500", "Failed", "#9B3836", "#253D36" )
```
