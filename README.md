# Cookie Cats A/B Test

Cookie Cats is a mobile puzzle game. As players progress, they reach "gates"
that make them wait or make an in-app purchase before continuing. This project
tests whether moving the first gate from level 30 to level 40 affects retention.

## Hypothesis
- **H0:** retention is the same with the gate at level 30 or 40.
- **H1:** retention differs.
- **Primary metric:** 7-day retention. **Secondary:** 1-day retention.
- **Significance level:** 0.05

## Data
Download `cookie_cats.csv` from the Cookie Cats dataset on Kaggle and place it
in `data/`.

| Column | Meaning |
|---|---|
| userid | Player ID |
| version | gate_30 (control) or gate_40 (test) |
| sum_gamerounds | Rounds played in the first 14 days |
| retention_1 | Played again 1 day after installing |
| retention_7 | Played again 7 days after installing |

## Method
1. Data quality checks
2. Sample ratio mismatch check
3. Retention comparison by group
4. Two-proportion z-test with 95% confidence intervals

## How to run
```bash
pip install -r requirements.txt
python src/ab_test.py
```

## Results
| Metric | gate_30 | gate_40 | Difference (95% CI) | p-value |
|---|---|---|---|---|
| 7-day retention | _ | _ | _ | _ |
| 1-day retention | _ | _ | _ | _ |

Sample ratio mismatch p-value: _

![Retention](retention.png)

## Recommendation
_Keep the gate at level 30 or move it to 40, and why._

## Limitations
_For example: no revenue data, and any issues found in the data checks._
