"""Supplier price and delivery scorecard from Synthetic_Inputs.xlsx (FactPO)."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["svg.hashsalt"] = "fixed"
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
SRC = ROOT / "Synthetic_Inputs.xlsx"
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)
BLUE, ORANGE, GREY = "#1f4e79", "#e08a1e", "#9aa5b1"


def clean(ax, title, ylabel=""):
    ax.set_title(title, loc="left", fontsize=11, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(IMG / name, format="svg")
    plt.close(fig)

f = pd.read_excel(SRC, sheet_name="FactPO")
f["Spend"] = f.Received_kg * f.Actual_EGP_kg
f["Std_Cost"] = f.Received_kg * f.Standard_EGP_kg
f["Price_Var"] = f.Spend - f.Std_Cost  # receipt-price variance on received kg
assert len(f) == 48 and f.PO_Line.is_unique
assert f.Spend.sum() == 823800 and f.Price_Var.sum() == 16500


def card(col):
    g = f.groupby(col).agg(Lines=("PO_Line", "count"), Ordered_kg=("Ordered_kg", "sum"), Received_kg=("Received_kg", "sum"),
                           Spend=("Spend", "sum"), Price_Var=("Price_Var", "sum"), Std_Cost=("Std_Cost", "sum"),
                           Delivered=("Delivered_Flag", "sum"), OnTime=("OnTime_Flag", "sum"), Delay_Days=("Delay_Days", "sum"))
    g["Price_Var_Pct"] = g.Price_Var / g.Std_Cost * 100
    g["Fill_Rate_Pct"] = g.Received_kg / g.Ordered_kg * 100          # includes undelivered lines as zero
    g["OnTime_Rate_Pct"] = g.OnTime / g.Delivered * 100               # delivered lines only
    g["Avg_Delay_Days"] = g.Delay_Days / g.Delivered
    return g.drop(columns=["Std_Cost"]).round(2)


print(f"Spend {f.Spend.sum():,.0f} | price variance {f.Price_Var.sum():,.0f} | undelivered lines {(f.Delivered_Flag==0).sum()}")
for c in ["Supplier", "Material", "Month"]:
    g = card(c); print("\n", g.to_string()); g.to_csv(ROOT / f"scorecard_by_{c.lower()}.csv")

s = card("Supplier")
fig, ax = plt.subplots(1, 3, figsize=(12, 3.8))
ax[0].bar(s.index, s.Price_Var, color=ORANGE); clean(ax[0], "Receipt-price variance (EGP)")
ax[1].bar(s.index, s.OnTime_Rate_Pct, color=BLUE); ax[1].set_ylim(0, 100); clean(ax[1], "On-time rate (%, delivered lines)")
ax[2].bar(s.index, s.Fill_Rate_Pct, color=GREY); ax[2].set_ylim(0, 105); clean(ax[2], "Fill rate (%, received / ordered)")
for a, col in zip(ax, ["Price_Var", "OnTime_Rate_Pct", "Fill_Rate_Pct"]):
    for k, v in enumerate(s[col]): a.text(k, v, f"{v:,.1f}", ha="center", va="bottom", fontsize=9)
save(fig, "supplier_scorecard.svg")

print("\nAll checks passed.")
