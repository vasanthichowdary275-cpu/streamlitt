import streamlit as st

st.set_page_config(page_title="Dream Events Planner", layout="centered")

# Title
st.title("🎉 Dream Events Planner")

st.write("Welcome! Book your Marriage, Birthday or Corporate Events easily.")

# Dropdown (Select box)
event = st.selectbox(
    "Select Event Type",
    ["Wedding", "Birthday", "Corporate", "Family Function"]
)

# Form
name = st.text_input("Your Name")
phone = st.text_input("Phone Number")
date = st.date_input("Event Date")
details = st.text_area("Event Details")

# Button
if st.button("Book Now"):
    st.success(f"✅ Thank you {name}! Your {event} booking is received. We will contact you soon.")