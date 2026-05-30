"""Synthetic telecom customer data generator.

Generates realistic customer records with reproducible seed.
Saves CSV to `telecom-dashboard/data/customers.csv` by default.
"""
from __future__ import annotations
import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta


def generate_data(seed: int = 42, n_customers: int = 20000, out_path: str | None = None) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    base_dir = os.path.dirname(__file__)
    if out_path is None:
        out_path = os.path.join(base_dir, "customers.csv")

    customer_id = [f"C{100000 + i}" for i in range(n_customers)]

    # Demographics
    gender = rng.choice(["Male", "Female", "Other"], size=n_customers, p=[0.48, 0.50, 0.02])
    age = np.clip(rng.normal(38, 12, size=n_customers).astype(int), 18, 85)

    # Regions with different weights and behaviour
    regions = ["North", "South", "East", "West", "Central"]
    region_weights = [0.2, 0.25, 0.2, 0.2, 0.15]
    region = rng.choice(regions, size=n_customers, p=region_weights)

    # Customer type and contract
    customer_type = rng.choice(["Residential", "Business"], size=n_customers, p=[0.85, 0.15])
    contract_types = ["Month-to-month", "Annual", "Multi-year"]
    contract_weights = [0.55, 0.35, 0.10]
    contract_type = rng.choice(contract_types, size=n_customers, p=contract_weights)

    # Internet service
    internet_types = ["None", "DSL", "Fiber", "Cable"]
    internet_prob = [0.05, 0.35, 0.4, 0.2]
    internet_service = rng.choice(internet_types, size=n_customers, p=internet_prob)

    payment_methods = ["Credit Card", "Direct Debit", "Bank Transfer", "Cash"]
    payment_weights = [0.45, 0.3, 0.15, 0.1]
    payment_method = rng.choice(payment_methods, size=n_customers, p=payment_weights)

    # Tenure: influenced by contract type
    tenure_months = np.zeros(n_customers, dtype=int)
    for i, ct in enumerate(contract_type):
        if ct == "Month-to-month":
            tenure_months[i] = max(1, int(rng.exponential(scale=10)))
        elif ct == "Annual":
            tenure_months[i] = max(6, int(rng.normal(24, 12)))
        else:  # Multi-year
            tenure_months[i] = max(12, int(rng.normal(48, 24)))

    # Monthly charges: depends on customer type and internet
    base_charge = np.where(customer_type == "Business", 80, 40)
    internet_premium = np.select([
        internet_service == "None",
        internet_service == "DSL",
        internet_service == "Cable",
        internet_service == "Fiber",
    ], [0, 10, 20, 35], default=10)

    monthly_charges = base_charge + internet_premium + rng.normal(0, 5, size=n_customers)
    monthly_charges = np.round(np.clip(monthly_charges, 10, None), 2)

    total_charges = np.round(monthly_charges * tenure_months + rng.normal(0, 20, size=n_customers), 2)
    total_charges = np.where(total_charges < 0, 0.0, total_charges)

    # Support tickets: more likely for low satisfaction and longer-tenure having more interactions
    avg_tickets = 0.5 + (tenure_months / 36)
    support_tickets = rng.poisson(avg_tickets)

    # Satisfaction score 1-10 inversely related to support tickets and churn drivers
    satisfaction = np.clip(10 - (support_tickets * 0.6) - (rng.normal(0, 1, size=n_customers)), 1, 10)
    satisfaction = np.round(satisfaction, 1)

    # Signup and last payment dates
    today = datetime.utcnow().date()
    max_days = 365 * 5
    signup_offsets = rng.integers(0, max_days, size=n_customers)
    signup_date = [today - timedelta(days=int(d)) for d in signup_offsets]
    last_payment_date = [sd + timedelta(days=int(30 * t)) for sd, t in zip(signup_date, tenure_months)]

    # Churn probability model (rules-based)
    churn_prob = np.full(n_customers, 0.05)
    # Contract impact
    churn_prob += np.where(contract_type == "Month-to-month", 0.20, 0.0)
    churn_prob += np.where(contract_type == "Annual", 0.05, 0.0)
    churn_prob += np.where(contract_type == "Multi-year", -0.03, 0.0)
    # Tenure effect
    churn_prob += np.where(tenure_months < 6, 0.08, 0.0)
    churn_prob += np.where(tenure_months > 36, -0.04, 0.0)
    # Satisfaction effect
    churn_prob += (5.5 - satisfaction) * 0.03
    # Support tickets
    churn_prob += np.clip((support_tickets - 1) * 0.02, -0.05, 0.25)
    # Payment method differences
    churn_prob += np.where(payment_method == "Cash", 0.02, 0.0)
    churn_prob += np.where(payment_method == "Direct Debit", -0.03, 0.0)
    # Regional adjustments
    region_adj = dict(North=0.0, South=0.02, East=-0.01, West=0.01, Central=0.0)
    churn_prob += np.array([region_adj[r] for r in region])

    churn_prob = np.clip(churn_prob, 0.01, 0.95)
    churn_status = rng.random(n_customers) < churn_prob

    df = pd.DataFrame({
        "customer_id": customer_id,
        "gender": gender,
        "age": age,
        "region": region,
        "customer_type": customer_type,
        "contract_type": contract_type,
        "internet_service": internet_service,
        "payment_method": payment_method,
        "tenure_months": tenure_months,
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "support_tickets": support_tickets,
        "customer_satisfaction": satisfaction,
        "signup_date": signup_date,
        "last_payment_date": last_payment_date,
        "churn_status": churn_status,
    })

    df.to_csv(out_path, index=False)
    print(f"Wrote {len(df)} records to {out_path}")
    return df


if __name__ == "__main__":
    generate_data()
