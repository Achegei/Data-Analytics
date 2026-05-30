import pandas as pd


def compute_kpis(df: pd.DataFrame) -> dict:
    total_customers = len(df)
    total_revenue = df["total_charges"].sum()
    churn_rate = df["churn_status"].mean()
    arpu = df["monthly_charges"].mean()
    avg_tenure = df["tenure_months"].mean()
    avg_satisfaction = df["customer_satisfaction"].mean()

    return {
        "total_customers": int(total_customers),
        "total_revenue": float(total_revenue),
        "churn_rate": float(churn_rate),
        "arpu": float(arpu),
        "avg_tenure": float(avg_tenure),
        "avg_satisfaction": float(avg_satisfaction),
    }
