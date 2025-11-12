import streamlit as st

# Page title
st.set_page_config(page_title="Contact Form", page_icon="📋", layout="centered")

# Main container
st.markdown(
    """
    <h2 style='text-align:center; color:#007bff;'>Enter Your Details</h2>
    """,
    unsafe_allow_html=True
)

# Form
with st.form("contact_form"):
    name = st.text_input("Name")
    contact = st.text_input("Contact Number")
    location = st.text_input("Location")
    email = st.text_input("Email")

    submitted = st.form_submit_button("Submit")

    if submitted:
        if name and contact and location and email:
            st.success("✅ Thank you! Your details have been submitted.")
        else:
            st.warning("⚠️ Please fill in all the fields.")
