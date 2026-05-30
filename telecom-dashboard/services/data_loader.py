import os
import pandas as pd
from data import synthetic_data_generator as gen


def get_data_path() -> str:
    base = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base, "data", "customers.csv")


def load_data(regenerate: bool = False) -> pd.DataFrame:
    path = get_data_path()
    if regenerate or not os.path.exists(path):
        gen.generate_data(out_path=path)
    return pd.read_csv(path, parse_dates=["signup_date", "last_payment_date"]) 
