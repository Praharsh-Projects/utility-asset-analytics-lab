from __future__ import annotations

import pandas as pd
import streamlit as st

from app.pipeline import AssetAnalyticsPipeline

st.set_page_config(page_title="Utility Asset Analytics Lab", layout="wide")

pipeline = AssetAnalyticsPipeline()
view = pipeline.build_health_view().sort_values("risk_score", ascending=False)

st.title("Utility Asset Analytics Lab")
st.caption("Telemetry-driven health scoring and maintenance recommendations for utility infrastructure assets.")

col1, col2, col3 = st.columns(3)
col1.metric("Assets monitored", len(view))
col2.metric("Average health index", f"{view['health_index'].mean():.1f}")
col3.metric("Critical/high assets", int(view[view['severity'].isin(['critical', 'high'])].shape[0]))

st.subheader("Asset Risk Overview")
st.dataframe(
    view[["asset_id", "asset_type", "location", "severity", "risk_score", "health_index", "priority"]],
    use_container_width=True,
)

st.subheader("Recommendation Queue")
for _, row in view.iterrows():
    with st.container(border=True):
        st.markdown(f"**{row['asset_id']}** · {row['asset_type']} · {row['location']}")
        st.write(f"Severity: {row['severity']} | Priority: {row['priority']} | Risk score: {row['risk_score']}")
        st.write(f"Recommended action: {row['action']}")
        st.write(f"Rationale: {row['rationale']}")
        st.write("Drivers: " + ", ".join(row["reasons"]))

st.subheader("Health Distribution")
chart_df = pd.DataFrame({"asset_id": view["asset_id"], "health_index": view["health_index"]})
st.bar_chart(chart_df.set_index("asset_id"))
