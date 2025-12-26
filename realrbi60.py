import streamlit as st
import pandas as pd
import random

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="RBI Monitoring Simulator",
    layout="wide"
)

st.title("🏦 RBI Monitoring Simulator")

st.write("""
This dashboard simulates how the **Reserve Bank of India (RBI)** monitors:

1. Banks’ Financial Health  
2. Transactions & Fraud Indicators  
3. Compliance with RBI Guidelines  
4. Risk & Liquidity Metrics  

⚠️ *This is an educational simulation using RBI-style logic.*
""")

# =================================
# 1. BANK FINANCIAL HEALTH (SIMULATED)
# =================================
st.header("1️⃣ Banks’ Financial Health")

st.write("Key supervisory indicators used by RBI:")

capital_adequacy = st.slider("Capital Adequacy Ratio (CAR %)", 8.0, 20.0, 12.5)
npa_ratio = st.slider("Gross NPA Ratio (%)", 0.0, 15.0, 4.2)
roe = st.slider("Return on Equity (ROE %)", -5.0, 20.0, 11.0)

health_score = 0
if capital_adequacy >= 10:
    health_score += 1
if npa_ratio <= 5:
    health_score += 1
if roe >= 10:
    health_score += 1

if health_score == 3:
    st.success("✅ Bank Financial Health: STRONG")
elif health_score == 2:
    st.warning("⚠️ Bank Financial Health: MODERATE")
else:
    st.error("❌ Bank Financial Health: WEAK")

health_df = pd.DataFrame({
    "Metric": ["Capital Adequacy (%)", "Gross NPA (%)", "ROE (%)"],
    "Value": [capital_adequacy, npa_ratio, roe]
})

st.table(health_df)

# =================================
# 2. TRANSACTIONS & FRAUD
# =================================
st.header("2️⃣ Transactions & Fraud Indicators")

daily_txn = st.number_input("Daily Transaction Volume (₹ Crore)", 100, 500000, 85000)
fraud_rate = st.slider("Fraud Rate (%)", 0.0, 5.0, 1.1)

if fraud_rate > 2.5:
    st.error("🚨 High Fraud Risk Detected")
else:
    st.success("✅ Fraud Risk Under Control")

st.metric("Fraud Rate", f"{fraud_rate:.2f}%")

# =================================
# 3. COMPLIANCE WITH RBI GUIDELINES
# =================================
st.header("3️⃣ Compliance with RBI Guidelines")

kyc = st.checkbox("KYC Compliance", True)
aml = st.checkbox("AML Compliance", True)
crr_slr = st.checkbox("CRR / SLR Compliance", True)
reporting = st.checkbox("Timely Regulatory Reporting", True)

compliance_df = pd.DataFrame({
    "Requirement": [
        "KYC",
        "AML",
        "CRR / SLR",
        "Regulatory Reporting"
    ],
    "Status": [
        "Compliant" if kyc else "Non-Compliant",
        "Compliant" if aml else "Non-Compliant",
        "Compliant" if crr_slr else "Non-Compliant",
        "Compliant" if reporting else "Non-Compliant"
    ]
})

st.table(compliance_df)

# =================================
# 4. RISK & LIQUIDITY METRICS
# =================================
st.header("4️⃣ Risk & Liquidity Metrics")

lcr = st.slider("Liquidity Coverage Ratio (LCR %)", 50, 200, 115)
nsfr = st.slider("Net Stable Funding Ratio (NSFR %)", 50, 200, 108)

if lcr >= 100 and nsfr >= 100:
    st.success("✅ Liquidity Position: SAFE")
else:
    st.error("⚠️ Liquidity Risk Detected")

st.metric("LCR", f"{lcr}%")
st.metric("NSFR", f"{nsfr}%")

# Simulated systemic risk trend
risk_data = pd.DataFrame({
    "Systemic Risk Index": [round(random.uniform(0.7, 1.3), 2) for _ in range(15)]
})

st.line_chart(risk_data)

# ---------------------------------
# Footer
# ---------------------------------
st.markdown("---")
st.caption("RBI Monitoring Simulator • Educational Use Only")
