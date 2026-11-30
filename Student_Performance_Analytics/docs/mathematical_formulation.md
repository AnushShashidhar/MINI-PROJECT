# Mathematical Formulation – PS2

## Objective

Analyse the supplied student dataset using descriptive statistics, Pearson correlation, simple linear regression, and a transparent experimental screening rule. The optional Gemini stage explains aggregate computed findings in ordinary plain text; the application does not require JSON output.

## Inputs

For each student `i`:

- `xᵢ`: weekly study time in hours (`StudyTimeWeekly`)
- `aᵢ`: number of absences (`Absences`)
- `gᵢ`: GPA (`GPA`), bounded from 0 to 4 in this dataset
- `n`: number of student records

## Descriptive statistics

Mean GPA:

`ḡ = (1/n) × Σgᵢ`

Sample GPA variance:

`s²g = [Σ(gᵢ − ḡ)²] / (n − 1)`

## Correlation

Pearson correlation between study time and GPA:

`rₓg = Σ[(xᵢ − x̄)(gᵢ − ḡ)] / √{Σ(xᵢ − x̄)² × Σ(gᵢ − ḡ)²}`

Pearson correlation between absences and GPA is defined similarly as `rₐg`, replacing `xᵢ` with `aᵢ`.

## Simple linear regression

`ĝᵢ = β₀ + β₁xᵢ`

The coefficients are estimated using least squares on the training partition. The split is 80% training and 20% testing, with `random_state=42`.

Evaluation metrics on held-out test data:

- `MAE = (1/m) × Σ|gᵢ − ĝᵢ|`
- `RMSE = √[(1/m) × Σ(gᵢ − ĝᵢ)²]`
- `R² = 1 − [Σ(gᵢ − ĝᵢ)² / Σ(gᵢ − ḡtest)²]`

## Experimental screening rule

Default configurable parameters are `τg = 1.5` GPA and `τa = 10` absences. They are not official institutional thresholds.

- `Highᵢ` when `(gᵢ < τg) AND (aᵢ ≥ τa)`.
- `Medium` when exactly one of the two conditions is true.
- `Lower` when neither condition is true.

## Assumptions and limitations

1. GPA values in this dataset are on a 0–4 scale.
2. Each row represents one student.
3. The current regression uses study time as its only predictor.
4. The dataset does not contain repeated dates or assessment periods; no longitudinal trend is inferred.
5. The dataset does not contain subject-wise marks or attendance percentage for this analysis.
6. The screening thresholds are experimental and require institutional review before practical use.
7. Correlation does not imply causation.
8. Gemini receives aggregate computed values and screening counts, not raw student records.

## Outputs

- Summary statistics and correlation coefficients.
- Regression coefficients and held-out test metrics.
- Three Matplotlib charts.
- Experimental screening CSV.
- `report.txt` containing computed results and optional Gemini plain-text insights.
