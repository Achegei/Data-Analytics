import streamlit as st
from services import data_loader, analytics


def run():
    st.title("Revenue Analysis")
    df = data_loader.load_data()

    st.subheader("Revenue by Region")
    rev = analytics.revenue_by_region(df)
    st.bar_chart(rev.set_index("region")["total_charges"]) 


if __name__ == "__main__":
    run()
