"""Streamlit app entry that ensures data exists and shows high-level KPIs.
"""
import streamlit as st
from services import data_loader, kpis
from pathlib import Path
import streamlit.components.v1 as components
from utils import icons


def load_css() -> None:
    css_path = Path(__file__).parent / "assets" / "style.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)


def kpi_card(label: str, value: str, icon_name: str | None = None) -> str:
    icon_html = icons.inline_icon_html(icon_name, color='white') if icon_name else ""
    return (
        f"<div class='kpi-card'>"
        f"<div style='display:flex;align-items:center;gap:12px'>"
        f"<div style='width:36px;height:36px;flex:0 0 36px'>{icon_html}</div>"
        f"<div>"
        f"<div class='kpi-label'>{label}</div>"
        f"<div class='kpi-value'>{value}</div>"
        f"</div></div></div>"
    )


def main():
    st.set_page_config(page_title="Telecom Dashboard", layout="wide")
    load_css()

    # Header
    df = data_loader.load_data()
    stats = kpis.compute_kpis(df)
    # Embed logo SVG
    logo_path = Path(__file__).parent / "assets" / "icons" / "icon-logo.svg"
    logo_svg = logo_path.read_text() if logo_path.exists() else ""
    st.markdown(
        f"<div class='header'><div class='brand'>{logo_svg}<div style='display:inline-block;margin-left:12px'><h1>Telecom Analytics</h1><p>Customer churn, revenue, and retention insights</p></div></div><div style='margin-left:auto'><span class='cta'>Executive View</span></div></div>",
        unsafe_allow_html=True,
    )

    # KPI row
    st.markdown(
        "<div class='kpi-row'>"
        + kpi_card("Total Customers", f"{stats['total_customers']:,}", icon_name='users')
        + kpi_card("Total Revenue", f"${stats['total_revenue']:.0f}", icon_name='chart')
        + kpi_card("Churn Rate", f"{stats['churn_rate']*100:.2f}%", icon_name='home')
        + kpi_card("ARPU", f"${stats['arpu']:.2f}", icon_name='chart')
        + "</div>",
        unsafe_allow_html=True,
    )

    st.markdown("<div class='panel'><div class='section-title'>Overview</div><p style='color:#cbd5e1'>Use the left sidebar to switch to detailed pages for Customer, Revenue, Churn and Recommendations.</p></div>", unsafe_allow_html=True)

    # Animated counters (small HTML widget)
    def animated_counter(label: str, value: float, suffix: str = "", duration: int = 1500) -> None:
        html = f"""
        <div style='display:inline-block;margin-right:14px'>
          <div style='color:#9aa4b2;font-size:12px'>{label}</div>
          <div style='font-size:28px;color:#fff;font-weight:800' id='cnt-{label.replace(' ','')}'></div>
        </div>
        <script>
        const el = document.getElementById('cnt-{label.replace(' ','')}');
        const end = {int(value)};
        let start = 0;
        const dur = {duration};
        const step = (timestamp, startTime=performance.now()) => {{
          const progress = Math.min((timestamp - startTime) / dur, 1);
          el.innerText = Math.floor(progress * end).toLocaleString() + '{suffix}';
          if (progress < 1) requestAnimationFrame(step);
        }};
        requestAnimationFrame(step);
        </script>
        """
        components.html(html, height=60)

    # show a compact row of animated counters
    with st.container():
        st.markdown("<div style='display:flex;gap:24px;align-items:center;margin-top:12px'>", unsafe_allow_html=True)
        animated_counter('Total Customers', stats['total_customers'])
        animated_counter('Total Revenue', stats['total_revenue'], suffix='')
        animated_counter('Churn Rate (%)', round(stats['churn_rate']*100))
        st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
