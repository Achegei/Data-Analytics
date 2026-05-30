import pandas as pd


def churn_by_contract(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("contract_type")["churn_status"].mean().reset_index().sort_values(by="churn_status", ascending=False)


def revenue_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("region")["total_charges"].sum().reset_index().sort_values(by="total_charges", ascending=False)
