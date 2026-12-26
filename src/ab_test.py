import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import chisquare
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

df = pd.read_csv(dataset_path)

# 1. Data checks
print(df.isna().sum())
print("Duplicate users:", df.userid.duplicated().sum())
print(df.sum_gamerounds.describe())

# Sample ratio mismatch (assumes a planned 50/50 split)
counts = df.version.value_counts()
print(counts)
print("SRM p-value:", chisquare(counts).pvalue)

# 2. Retention by group
summary = df.groupby("version")[["retention_1", "retention_7"]].mean()
print(summary)
summary.T.plot.bar(rot=0, ylabel="Retention rate")
plt.tight_layout()
plt.savefig("retention.png")

# 3. Two-proportion z-test (difference = gate_40 - gate_30)
for metric in ["retention_7", "retention_1"]:
    g = df.groupby("version")[metric].agg(["sum", "count"])
    x40, n40 = g.loc["gate_40"]
    x30, n30 = g.loc["gate_30"]
    _, p = proportions_ztest([x40, x30], [n40, n30])
    low, high = confint_proportions_2indep(x40, n40, x30, n30, compare="diff")
    print(f"{metric}: diff={x40/n40 - x30/n30:.4f}, "
          f"95% CI [{low:.4f}, {high:.4f}], p={p:.4f}")
