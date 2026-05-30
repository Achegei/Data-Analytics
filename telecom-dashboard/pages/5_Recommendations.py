import streamlit as st
from services import data_loader, recommendations


def run():
    st.title("Recommendations")
    df = data_loader.load_data()
    recs = recommendations.generate_recommendations(df)

    for r in recs:
        st.subheader(r["observation"])
        st.write("**Insight:**", r["insight"]) 
        st.write("**Recommended action:**", r["action"]) 
        st.write("**Expected impact:**", r["impact"]) 


if __name__ == "__main__":
    run()
