import streamlit as st
from services import data_loader
import pandas as pd


def run():
    st.title("Customer Analysis")
    df = data_loader.load_data()

    st.subheader("Customer distribution by type")
    st.markdown("<div class='section-title'>Customer Segments</div>", unsafe_allow_html=True)
    st.bar_chart(df["customer_type"].value_counts())

    st.subheader("Age distribution")
    st.markdown("<div class='section-title'>Age bands</div>", unsafe_allow_html=True)
    age_bins = pd.cut(df["age"], bins=10)
    age_counts = age_bins.value_counts().sort_index()
    # Convert IntervalIndex to string labels for Vega/Altair compatibility
    age_counts.index = age_counts.index.astype(str)
    st.bar_chart(age_counts)


if __name__ == "__main__":
    run()
