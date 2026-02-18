import streamlit as st
import pandas as pd
from ai import classify_lead
from followup import generate_followup
from storage import load_leads, save_lead

st.title("Lead Qualification & Follow-Up Automation (JSON Version)")

# ---- Add new lead ----
st.subheader("Add New Lead")
with st.form("lead_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    source = st.text_input("Source")
    submitted = st.form_submit_button("Submit")

    if submitted:
        # classify lead
        status = classify_lead(name, email, source)
        # generate follow-up message
        followup = generate_followup(name, status)
        # save lead
        lead = {
            "name": name,
            "email": email,
            "phone": phone,
            "source": source,
            "status": status,
            "followup": followup
        }
        save_lead(lead)
        st.success(f"Lead saved! Status: {status.upper()} | Follow-up: {followup}")

# ---- Display all leads ----
st.subheader("CRM Dashboard")
leads = load_leads()
if leads:
    df = pd.DataFrame(leads)
    st.dataframe(df)
else:
    st.info("No leads yet.")
