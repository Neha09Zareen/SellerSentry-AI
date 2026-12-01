
import streamlit as st
import plotly.graph_objects as go
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from scraper.amazon_scraper import scrape_seller
from risk_engine import calculate_trust_score

st.set_page_config(page_title="SellerSentry AI", page_icon="🛡️", layout="wide")

st.title("🛡 SellerSentry AI")
st.caption("AI Powered Amazon Seller Risk Analysis")

seller_url = st.text_input("Amazon Seller URL")

if st.button("Analyze Seller"):
    if not seller_url.strip():
        st.warning("Please enter an Amazon Seller URL.")
        st.stop()

    with st.spinner("Analyzing seller..."):
        seller_data = scrape_seller(seller_url)
        result = calculate_trust_score(seller_data)

    score = result["trust_score"]
    risk = result["risk_level"]
    color = {"Low":"green","Medium":"gold","High":"red"}[risk]

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={"suffix":"/100"},
        title={"text":"Trust Score"},
        gauge={
            "axis":{"range":[0,100]},
            "bar":{"color":color},
            "bgcolor":"#222"
        }
    ))
    fig.update_layout(height=350,paper_bgcolor="#0e1117",font={"color":"white"})
    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Seller Information")
    st.write(result["seller_name"])

    st.subheader("Reasons")
    for r in result["reasons"]:
        st.write("✅", r)
