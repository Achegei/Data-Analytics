import streamlit as st
from services import data_loader, kpis
from pathlib import Path


def load_css():
    css_path = Path(__file__).parents[1] / "assets" / "style.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)


def run():
    load_css()
    df = data_loader.load_data()
    stats = kpis.compute_kpis(df)

    # Keep a lightweight card row here too, using local icons
    from utils import icons
    kc = (
        "<div class='kpi-row'>"
        + "<div class='kpi-card'>" + icons.inline_icon_html('users') + "<div style='display:inline-block;margin-left:10px'><div class='kpi-label'>Total Customers</div><div class='kpi-value'>" + f"{stats['total_customers']:,}" + "</div></div></div>"
        + "<div class='kpi-card'>" + icons.inline_icon_html('chart') + "<div style='display:inline-block;margin-left:10px'><div class='kpi-label'>Total Revenue</div><div class='kpi-value'>" + f"${stats['total_revenue']:.0f}" + "</div></div></div>"
        + "</div>"
    )
    st.markdown(kc, unsafe_allow_html=True)

    st.markdown("<div class='panel'><div class='section-title'>Executive Summary</div><p style='color:#cbd5e1'>High-level view of customer and revenue performance with recommended actions in Recommendations page.</p></div>", unsafe_allow_html=True)


if __name__ == "__main__":
    run()
