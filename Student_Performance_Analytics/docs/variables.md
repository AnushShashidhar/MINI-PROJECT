# Variable Classification – PS2

The dataset has 2,392 rows and 15 columns. The current analysis focuses on `StudyTimeWeekly`, `Absences`, and `GPA`. The other dataset columns remain available for future exploratory analysis.

| Symbol / name | Meaning | Kind | Type / range in current dataset | Source | Used in |
|---|---|---|---|---|---|
| n | Number of student records | Structural | Integer, 2,392 in supplied file | CSV row count | Summary and model split |
| xᵢ | Weekly study time for student i | Input | Float, observed range 0–about 20 hours | `StudyTimeWeekly` | Correlation and regression |
| aᵢ | Absences for student i | Input | Non-negative integer, observed range 0–29 | `Absences` | Correlation and screening |
| gᵢ | GPA for student i | Input / outcome | Float, 0–4 | `GPA` | Summary, correlation, regression |
| ḡ | Mean GPA | Derived | Float | Mean of `GPA` | Summary |
| s²g | Sample variance of GPA | Derived | Non-negative float | Sample variance of `GPA` | Summary |
| rₓg | Pearson correlation of study time and GPA | Derived | Float, −1 to 1 | Pearson correlation | Findings |
| rₐg | Pearson correlation of absences and GPA | Derived | Float, −1 to 1 | Pearson correlation | Findings |
| β₀ | Regression intercept | Derived | Float | Least-squares regression | GPA estimate |
| β₁ | Regression slope | Derived | Float, GPA units per study hour | Least-squares regression | GPA estimate |
| R² | Coefficient of determination | Derived metric | Float, may be negative on test data | Held-out test predictions | Model evaluation |
| MAE | Mean absolute error | Derived metric | Non-negative float | Held-out test predictions | Model evaluation |
| RMSE | Root mean squared error | Derived metric | Non-negative float | Held-out test predictions | Model evaluation |
| τg | GPA screening threshold | Parameter | Default 1.5, configurable | Project choice; justify before interpretation | Screening rule |
| τa | Absence screening threshold | Parameter | Default 10, configurable | Project choice; justify before interpretation | Screening rule |
| RiskLevel | Experimental screening category | Output | `High`, `Medium`, `Lower` | Rule using GPA and absences | CSV and report |

## Screening rule

- `High`: GPA < τg **and** absences ≥ τa.
- `Medium`: exactly one of those conditions is true.
- `Lower`: neither condition is true.

These thresholds are provisional project parameters. They are not validated institutional rules and should not be used as a definitive judgement about an individual student.

## Scope notes

- The file has one record per student and no assessment-date field. The current regression is not a time trend.
- There are no subject-wise marks or attendance percentages in the supplied dataset.
- Correlation indicates association, not causation.
