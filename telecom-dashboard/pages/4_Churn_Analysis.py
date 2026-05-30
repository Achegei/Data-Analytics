import streamlit as st
from services import data_loader, analytics


def run():
    st.title("Churn Analysis")
    df = data_loader.load_data()

    st.subheader("Churn by Contract Type")
    churn = analytics.churn_by_contract(df)
    st.bar_chart(churn.set_index("contract_type")["churn_status"]) 


if __name__ == "__main__":
    run()
