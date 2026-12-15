from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.transforms as mtransforms
import pandas as pd
from load import load_weights
from style import apply_style, month_axis

ROOT = Path(__file__).resolve().parents[1]
apply_style()

df = load_weights()
events = pd.read_csv(ROOT / "data" / "events.csv", parse_dates=["date"])

fig, ax = plt.subplots()

# Real readings
ax.plot(df["date"], df["weight_kg"], "o", ms=4, color="black", label="Weigh-in")

# Missing weigh-ins: red crosses along the bottom edge
bottom = mtransforms.blended_transform_factory(ax.transData, ax.transAxes)
missing = df.loc[~df["measured"], "date"]
ax.plot(missing, [0.03] * len(missing), "x", color="red", ms=7, mew=1.5,
        transform=bottom, clip_on=False, label="Missing weigh-in")

# Pre-registered events, each named in the legend
for _, row in events.iterrows():
    ax.axvline(row["date"], color="black", linestyle="--", linewidth=0.8,
               label=f"{row['event']} ({row['date']:%-d %b})")

n_measured = df["measured"].sum()
ax.set_title(f"Figure 1. Raw weigh-ins (n = {n_measured} of {len(df)})")
ax.set_xlabel("Date")
ax.set_ylabel("Weight (kg)")
month_axis(ax)
ax.legend(loc="upper right")
fig.tight_layout()

out = ROOT / "figures" / "raw.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out)
print(f"Saved {out}")