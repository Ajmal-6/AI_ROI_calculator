# --------------------------------------------------------------
# AI ROI Calculator – Document Processing Use‑Case
# --------------------------------------------------------------
# Author: <Your Name>
# Date:   2026‑02‑05
# --------------------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display


# ------------------------------------------------------------------
# 1️⃣  INPUT – ASSUMPTIONS (replace with your own numbers)
# ------------------------------------------------------------------
assumptions = {
    "use_case": "AI Document‑Processing System",
    "manual_employees": 15,          # FTEs
    "manual_hours_per_month": 120,   # h per employee
    "hourly_cost": 45,              # $/h (fully loaded)
    "impl_cost": 85_000,             # $ one‑time
    "cloud_monthly": 3_200,          # $ per month
    "api_monthly": 1_500,            # $ per month
    "maint_monthly": 2_500,          # $ per month
    "time_reduction_pct": 0.70,      # % of manual time saved
}

# ------------------------------------------------------------------
# 2️⃣  CALCULATIONS – MANUAL COST
# ------------------------------------------------------------------
manual_monthly_cost = (
    assumptions["manual_employees"]
    * assumptions["manual_hours_per_month"]
    * assumptions["hourly_cost"]
)
manual_annual_cost = manual_monthly_cost * 12

# ------------------------------------------------------------------
# 3️⃣  CALCULATIONS – AI COST
# ------------------------------------------------------------------
ai_monthly_ops = assumptions["cloud_monthly"] + assumptions["api_monthly"] + assumptions["maint_monthly"]
ai_annual_ops = ai_monthly_ops * 12
total_ai_1yr_cost = assumptions["impl_cost"] + ai_annual_ops

# ------------------------------------------------------------------
# 4️⃣  ROI METRICS (baseline / expected case)
# ------------------------------------------------------------------
savings_annual = manual_annual_cost - total_ai_1yr_cost
roi_pct = (savings_annual / total_ai_1yr_cost) * 100
payback_months = assumptions["impl_cost"] / (savings_annual / 12)  # months needed to cover impl cost

print("=== Baseline (Expected) ===")
print(f"Annual Manual Cost   : ${manual_annual_cost:,.0f}")
print(f"Total AI Cost (1 yr) : ${total_ai_1yr_cost:,.0f}")
print(f"Annual Savings       : ${savings_annual:,.0f}")
print(f"ROI                  : {roi_pct:,.1f}%")
print(f"Pay‑back period      : {payback_months:.1f} months")

# ------------------------------------------------------------------
# 5️⃣  SCENARIO SIMULATION
# ------------------------------------------------------------------
scenarios = {
    "Best":    {"impl_mult": 0.9, "ops_mult": 0.8, "time_save_mult": 0.75},
    "Expected": {"impl_mult": 1.0, "ops_mult": 1.0, "time_save_mult": 1.0},
    "Worst":   {"impl_mult": 1.2, "ops_mult": 1.3, "time_save_mult": 1.25},
}

rows = []
for name, mult in scenarios.items():
    impl_cost = assumptions["impl_cost"] * mult["impl_mult"]
    ops_monthly = ai_monthly_ops * mult["ops_mult"]
    ops_annual = ops_monthly * 12
    total_cost = impl_cost + ops_annual
    
    # we assume time reduction % changes (affects *only* the manual labour cost saved)
    saved_manual = manual_annual_cost * (assumptions["time_reduction_pct"] * mult["time_save_mult"])
    annual_savings = saved_manual - (impl_cost + ops_annual - assumptions["impl_cost"])  # net saving vs baseline manual
    
    roi = (saved_manual - total_cost) / total_cost * 100
    pb = impl_cost / (saved_manual / 12)   # months to recover implementation only
    
    rows.append({
        "Scenario": name,
        "Impl Cost": impl_cost,
        "Ops Annual": ops_annual,
        "Total 1‑yr Cost": total_cost,
        "Saved Manual Cost": saved_manual,
        "Annual Savings": saved_manual - total_cost,
        "ROI %": roi,
        "Pay‑back (mo)": pb
    })

df = pd.DataFrame(rows)
df.set_index("Scenario", inplace=True)
display(df.style.format({
    "Impl Cost": "${:,.0f}",
    "Ops Annual": "${:,.0f}",
    "Total 1‑yr Cost": "${:,.0f}",
    "Saved Manual Cost": "${:,.0f}",
    "Annual Savings": "${:,.0f}",
    "ROI %": "{:,.1f}%",
    "Pay‑back (mo)": "{:,.1f}"
}))

# ------------------------------------------------------------------
# 6️⃣  VISUALISATION
# ------------------------------------------------------------------
plt.figure(figsize=(8,4))
df["ROI %"].plot(kind="bar", color="#4C72B0")
plt.axhline(0, color="gray", linewidth=0.8)
plt.title("ROI % per Scenario")
plt.ylabel("ROI %")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,4))
df["Annual Savings"].plot(kind="bar", color="#55A868")
plt.title("Annual Savings (USD) per Scenario")
plt.ylabel("Savings $")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
