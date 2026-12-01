# Saved DAX measures

These 24 measures are extracted from the final semantic model. Rates use the current slicer context and preserve the distinction between labelled training rows and unlabelled test rows.

Approval Rate removes direct Outcome and Loan_Status filters for its denominator; other selected profile filters remain active. Under Dataset = Test it returns blank. Missing Values uses the disconnected DataQualityField list to choose the corresponding source-missingness flag.

## Applications

```dax
Applications = COUNTROWS ( Applications )
```

Format: `#,0`

## Labelled Applications

```dax
Labelled Applications = CALCULATE ( [Applications], KEEPFILTERS ( Applications[Dataset] = "Train" ) )
```

Format: `#,0`

## Unlabelled Applications

```dax
Unlabelled Applications = CALCULATE ( [Applications], KEEPFILTERS ( Applications[Dataset] = "Test" ) )
```

Format: `#,0`

## Approved Applications

```dax
Approved Applications = CALCULATE ( [Labelled Applications], REMOVEFILTERS ( Applications[Outcome], Applications[Loan_Status] ), Applications[Outcome] = "Approved" )
```

Format: `#,0`

## Not Approved Applications

```dax
Not Approved Applications = CALCULATE ( [Labelled Applications], REMOVEFILTERS ( Applications[Outcome], Applications[Loan_Status] ), Applications[Outcome] = "Not approved" )
```

Format: `#,0`

## Approval Rate

```dax
Approval Rate = DIVIDE ( [Approved Applications], CALCULATE ( [Labelled Applications], REMOVEFILTERS ( Applications[Outcome], Applications[Loan_Status] ) ) )
```

Format: `0.0%`

## Observed Loan Amounts

```dax
Observed Loan Amounts = COUNT ( Applications[LoanAmount] )
```

Format: `#,0`

## Missing Loan Amounts

```dax
Missing Loan Amounts = SUM ( Applications[LoanAmount_Missing] )
```

Format: `#,0`

## Median Loan Amount

```dax
Median Loan Amount = MEDIAN ( Applications[LoanAmount] )
```

Format: `#,0.00`

## Average Loan Amount

```dax
Average Loan Amount = AVERAGE ( Applications[LoanAmount] )
```

Format: `#,0.00`

## Recorded Loan Amount

```dax
Recorded Loan Amount = SUM ( Applications[LoanAmount] )
```

Format: `#,0.00`

## Median Total Income

```dax
Median Total Income = MEDIAN ( Applications[TotalIncome] )
```

Format: `#,0.00`

## Average Total Income

```dax
Average Total Income = AVERAGE ( Applications[TotalIncome] )
```

Format: `#,0.00`

## Median Applicant Income

```dax
Median Applicant Income = MEDIAN ( Applications[ApplicantIncome] )
```

Format: `#,0.00`

## Missing Credit History

```dax
Missing Credit History = SUM ( Applications[Credit_History_Missing] )
```

Format: `#,0`

## Missing Credit History Rate

```dax
Missing Credit History Rate = DIVIDE ( [Missing Credit History], [Applications] )
```

Format: `0.0%`

## Incomplete Applications

```dax
Incomplete Applications = CALCULATE ( [Applications], KEEPFILTERS ( Applications[Has_Missing_Data] = "Yes" ) )
```

Format: `#,0`

## Incomplete Application Rate

```dax
Incomplete Application Rate = DIVIDE ( [Incomplete Applications], [Applications] )
```

Format: `0.0%`

## Complete Applications

```dax
Complete Applications = CALCULATE ( [Applications], KEEPFILTERS ( Applications[Has_Missing_Data] = "No" ) )
```

Format: `#,0`

## IQR Review Applications

```dax
IQR Review Applications = CALCULATE ( [Applications], KEEPFILTERS ( Applications[Outlier_Flag] = "Review" ) )
```

Format: `#,0`

## Missing Feature Cells

```dax
Missing Feature Cells = SUM ( Applications[Missing_Field_Count] )
```

Format: `#,0`

## Observed Loan Coverage

```dax
Observed Loan Coverage = DIVIDE ( [Observed Loan Amounts], [Applications] )
```

Format: `0.0%`

## Missing Values

```dax
Missing Values = SWITCH ( SELECTEDVALUE ( DataQualityField[Field] ), "Gender", SUM ( Applications[Gender_Missing] ), "Married", SUM ( Applications[Married_Missing] ), "Dependents", SUM ( Applications[Dependents_Missing] ), "Education", SUM ( Applications[Education_Missing] ), "Self_Employed", SUM ( Applications[Self_Employed_Missing] ), "ApplicantIncome", SUM ( Applications[ApplicantIncome_Missing] ), "CoapplicantIncome", SUM ( Applications[CoapplicantIncome_Missing] ), "LoanAmount", SUM ( Applications[LoanAmount_Missing] ), "Loan_Amount_Term", SUM ( Applications[Loan_Amount_Term_Missing] ), "Credit_History", SUM ( Applications[Credit_History_Missing] ), "Property_Area", SUM ( Applications[Property_Area_Missing] ) )
```

Format: `#,0`

## Missing Value Rate

```dax
Missing Value Rate = DIVIDE ( [Missing Values], [Applications] )
```

Format: `0.0%`
