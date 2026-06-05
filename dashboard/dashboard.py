import sqlite3
import pandas as pd
import streamlit as st

# ---------------------------------
# CONFIG
# ---------------------------------

RISK_APPETITE = 10

st.set_page_config(
    page_title="RiskLens GRC",
    layout="wide"
)

# ---------------------------------
# LOAD DATA
# ---------------------------------

conn = sqlite3.connect("database/risklens.db")

df = pd.read_sql_query(
    "SELECT * FROM risks",
    conn
)

conn.close()

# ---------------------------------
# CALCULATIONS
# ---------------------------------

total_risks = len(df)

critical_risks = len(
    df[df["risk_level"] == "CRITICAL"]
)

high_risks = len(
    df[df["risk_level"] == "HIGH"]
)

medium_risks = len(
    df[df["risk_level"] == "MEDIUM"]
)

above_appetite = len(
    df[df["residual_risk"] > RISK_APPETITE]
)

# ---------------------------------
# HEADER
# ---------------------------------

st.title("RiskLens GRC")

st.markdown(
    """
AI-Assisted IT Risk Governance Platform
"""
)

# ---------------------------------
# METRICS
# ---------------------------------

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Risks",
    total_risks
)

col2.metric(
    "Critical Risks",
    critical_risks
)

col3.metric(
    "High Risks",
    high_risks
)

col4.metric(
    "Medium Risks",
    medium_risks
)

col5.metric(
    "Above Appetite",
    above_appetite
)

# ---------------------------------
# RISKS ABOVE APPETITE
# ---------------------------------

st.subheader("Risks Exceeding Appetite")

appetite_df = df[
    df["residual_risk"] > RISK_APPETITE
]

if len(appetite_df) > 0:

    st.dataframe(
        appetite_df[
            [
                "risk_title",
                "owner",
                "residual_risk",
                "risk_level"
            ]
        ],
        use_container_width=True
    )

else:

    st.success(
        "No risks currently exceed risk appetite."
    )

# ---------------------------------
# FULL RISK REGISTER
# ---------------------------------

st.subheader("Risk Register")

st.dataframe(
    df,
    use_container_width=True
)

# ---------------------------------
# RISK LEVEL DISTRIBUTION
# ---------------------------------

st.subheader("Risk Distribution")

risk_distribution = (
    df.groupby("risk_level")
      .size()
      .reset_index(name="count")
)

st.bar_chart(
    risk_distribution.set_index(
        "risk_level"
    )
)

# ---------------------------------
# TOP RISKS
# ---------------------------------

st.subheader("Top Risks by Residual Risk")

top_risks = (
    df.sort_values(
        by="residual_risk",
        ascending=False
    )
)

st.bar_chart(
    top_risks.set_index(
        "risk_title"
    )["residual_risk"]
)