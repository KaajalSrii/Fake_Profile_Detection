import streamlit as st
import requests

st.set_page_config(page_title="Fake Profile Detection", layout="centered")

st.title("🔍 Fake Profile Detection Platform")
st.caption("ML-Powered Suspicious Behaviour Analyzer")

st.divider()

st.subheader("Enter User Profile Data")

followers = st.number_input("Followers", min_value=0)
following = st.number_input("Following", min_value=0)
posts = st.number_input("Posts", min_value=0)
account_age = st.number_input("Account Age (days)", min_value=0)

if st.button("Analyze Profile"):

    try:
        response = requests.post(
            "http://localhost:8000/predict",  # change if needed
            json={
                "followers": followers,
                "following": following,
                "posts": posts,
                "account_age": account_age
            }
        )

        result = response.json()

        risk = result.get("risk_score", 0)
        label = result.get("label", "unknown")

        st.divider()
        st.subheader("Analysis Result")

        st.metric("Risk Score", f"{risk*100:.2f}%")

        if label.lower() == "fake":
            st.error("⚠ High Risk: Likely Fake Account")
        else:
            st.success("✅ Legitimate Account")

    except:
        st.error("Backend not reachable.")