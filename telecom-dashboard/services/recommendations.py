import pandas as pd


def generate_recommendations(df: pd.DataFrame) -> list:
    recs = []

    # Observation: month-to-month churn
    churn_ct = df.groupby("contract_type")["churn_status"].mean()
    mtm_churn = churn_ct.get("Month-to-month", 0)
    if mtm_churn > 0.2:
        recs.append({
            "observation": "High churn among Month-to-month customers",
            "insight": "Lack of long-term commitment increases departures",
            "action": "Introduce targeted incentives for annual upgrades",
            "impact": "Reduce churn among flexible customers and stabilize revenue",
        })

    # Observation: low satisfaction drives churn
    low_sat = df[df["customer_satisfaction"] < 5]
    if len(low_sat) / len(df) > 0.05:
        recs.append({
            "observation": "A non-trivial segment has low satisfaction",
            "insight": "Poor support or service quality likely driving churn",
            "action": "Investigate top issues and prioritize support improvements",
            "impact": "Improve retention and reduce support costs long-term",
        })

    # Revenue concentration
    rev_by_region = df.groupby("region")["total_charges"].sum()
    top_region = rev_by_region.idxmax()
    recs.append({
        "observation": f"Region {top_region} contributes the most revenue",
        "insight": "Focused sales/marketing in high-value regions yields ROI",
        "action": "Allocate more retention and upsell programs to this region",
        "impact": "Improve ARPU and lifetime value in strongest markets",
    })

    return recs
