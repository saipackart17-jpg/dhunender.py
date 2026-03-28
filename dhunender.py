import streamlit as st
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# ---------------- Google Sheet Connection ----------------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

sheet = client.open("NatakBooking").sheet1
# ---------------------------------------------------------

# Title
st.title("🎭 Dhunerder Natak Booking")

# Inputs
name = st.text_input("Enter Your Name")

show_time = st.selectbox(
    "Select Show Time",
    ["Morning Show", "Evening Show"]
)

# Auto seat generation
rows = ["A", "B", "C", "D"]
numbers = range(1, 11)
seats = [f"{row}{num}" for row in rows for num in numbers]

seat = st.selectbox("Select Seat", seats)

# Button
if st.button("Book Now"):
    if name.strip() == "":
        st.warning("Please enter your name")
    else:
        # ✅ Save to Google Sheet
        sheet.append_row([name, show_time, seat])

        st.success(f"Booking Confirmed for {name} 🎉")
        st.write(f"Show: {show_time}")
        st.write(f"Seat: {seat}")