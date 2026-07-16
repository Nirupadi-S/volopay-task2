import streamlit as st
import json

st.set_page_config(page_title="AI Customer Intelligence Dashboard", layout="wide")

st.title("🤖 AI Customer Intelligence Dashboard")

# Load data
with open("crm.json") as f:
    crm = json.load(f)

with open("support.json") as f:
    support = json.load(f)

with open("emails.json") as f:
    emails = json.load(f)

customer = crm[0]

col1, col2 = st.columns(2)

with col1:
    st.subheader("📋 CRM Information")
    st.write(f"**Customer:** {customer['customer']}")
    st.write(f"**Plan:** {customer['plan']}")
    st.write(f"**Renewal:** {customer['renewal']}")
    st.write(f"**Owner:** {customer['owner']}")

with col2:
    st.subheader("🎫 Support Tickets")
    for t in support:
        st.write("• " + t["ticket"])

st.subheader("📧 Customer Emails")
for e in emails:
    st.write("• " + e["email"])

st.divider()

st.subheader("🤖 AI Customer Summary")

summary = f"""
{customer['customer']} is an {customer['plan']} customer.
Renewal is due in {customer['renewal']}.
The customer has raised {len(support)} support tickets and recently expressed interest in upgrading.
"""

st.success(summary)

st.subheader("⚠️ Risks")
st.warning("""
- Renewal due soon
- Multiple support tickets
- Possible customer dissatisfaction
""")

st.subheader("💡 Opportunities")
st.info("""
- Upsell premium features
- Schedule a customer success call
- Offer onboarding assistance
""")

st.subheader("✅ Next Best Action")
st.success("""
Contact the customer within the next 24 hours, resolve open support issues, and schedule a renewal discussion with an upgrade proposal.
""")