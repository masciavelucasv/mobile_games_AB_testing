# Cookie Cats A/B Test

Cookie Cats is a mobile puzzle game. As players progress, they reach "gates"
that make them wait or make an in-app purchase before continuing. This project
tests whether moving the first gate from level 30 to level 40 affects retention.

**Result:** 7-day retention was lower with the gate at level 40, so I recommend
keeping it at level 30, pending a check of user assignment.

![Retention](retention.png)

## Hypothesis
- **H0:** retention is the same with the gate at level 30 or 40.
- **H1:** retention differs.
- **Primary metric:** 7-day retention. **Secondary:** 1-day retention.
- **Significance level:** 0.05

## Data
90,189 players from the Cookie Cats dataset on Kaggle. Download
`cookie_cats.csv` and place it in `data/`. No missing values or duplicate
users were found.

## Method
1. Data quality checks
2. Sample ratio mismatch (SRM) check
3. Retention comparison by group
4. Two-proportion z-test with 95% confidence intervals

## Results
| Metric | gate_30 | gate_40 | Difference (95% CI) | p-value |
|---|---|---|---|---|
| 7-day retention | 19.02% | 18.20% | -0.82 pp (-1.33 to -0.31) | 0.002 |
| 1-day retention | 44.82% | 44.23% | -0.59 pp (-1.24 to 0.06) | 0.07 |

Group sizes: 44,700 (gate_30) and 45,489 (gate_40).

## Recommendation
Keep the gate at level 30. The drop in 7-day retention is statistically
significant. The 1-day difference is not.

## Limitations
- The SRM check gave p = 0.0086 (assuming a planned 50/50 split), so user
  assignment should be verified.
- One player has 49,854 game rounds, an extreme outlier.
- The dataset has no revenue information.

## How to run
```bash
pip install -r requirements.txt
python src/ab_test.py
```
