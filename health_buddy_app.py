import streamlit as st

st.set_page_config(page_title="Health Buddy", page_icon="💖")

st.title("💖 Health Buddy App")
st.write("Your all-in-one simple health tracker!")

menu = st.sidebar.radio(
    "Select Section",
    ["Home", "BMI Checker", "Water Reminder", "Sleep Reminder", "Health Tips"]
)

# ---------------- HOME ----------------
if menu == "Home":
    st.header("👋 Welcome!")
    st.write("Use the sidebar to access BMI, water, sleep, and tips.")

# ---------------- BMI CHECKER ----------------
elif menu == "BMI Checker":
    st.header("🧮 BMI & Health Check")

    age = st.number_input("Age (years)", 1, 120)
    height = st.number_input("Height (cm)", 50, 250)
    weight = st.number_input("Weight (kg)", 10.0, 300.0)

    if st.button("Calculate BMI"):
        height_m
