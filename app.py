import streamlit as st
import datetime
import random
import os
from dotenv import load_dotenv
from google import genai
from utils import load_data, save_data
from PIL import Image

# ========================
# LOAD API KEY
# ========================
load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# ========================
# PAGE CONFIG
# ========================
st.set_page_config(page_title="CardioCareBot", layout="wide")

# ========================
# LOAD DATA SAFELY
# ========================
if "data" not in st.session_state:
    st.session_state["data"] = load_data()

data = st.session_state["data"]

# Ensure structure exists
data.setdefault("profile", {})
data.setdefault("medicines", [])
data.setdefault("health_logs", [])
data.setdefault("report_summary", "")

# ========================
# GLOBAL REMINDER BANNER
# ========================
current_time = datetime.datetime.now().strftime("%H:%M")

for reminder in data["medicines"]:
    reminder_time = reminder["time"]

    if reminder_time == current_time:
        st.error(f"💊 Time to take {reminder['medicine']}")

    elif reminder_time > current_time:
        st.info(f"Upcoming: {reminder['medicine']} at {reminder_time}")

# ========================
# SIDEBAR
# ========================
st.sidebar.title("🫀 CardioCareBot")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Patient Profile",
        "Report Analyzer",
        "Smart Chat",
        "Risk Score",
        "Emergency & Tracker",
        "Reminders",
        "Daily Tips",
    ],
)

# ========================
# HOME
# ========================
if menu == "Home":
    st.title("🫀 CardioCareBot")
    st.warning("This system does not replace professional medical advice.")

# ========================
# PATIENT PROFILE
# ========================
elif menu == "Patient Profile":
    st.header("👤 Patient Profile")

    profile = data["profile"]

    name = st.text_input("Name", value=profile.get("name", ""))
    age = st.number_input("Age", 1, 120, value=profile.get("age", 25))

    procedures = ["Angioplasty", "Bypass Surgery", "None"]
    procedure = st.selectbox(
        "Procedure",
        procedures,
        index=procedures.index(profile.get("procedure", "None"))
    )

    conditions_list = [
        "Diabetes",
        "Hypertension",
        "High Cholesterol",
        "Heart Disease"
    ]

    conditions = st.multiselect(
        "Medical Conditions",
        conditions_list,
        default=profile.get("conditions", [])
    )

    if st.button("Save Profile"):
        data["profile"] = {
            "name": name,
            "age": age,
            "procedure": procedure,
            "conditions": conditions,
        }
        save_data(data)
        st.success("Profile Saved Successfully!")

# ========================
# SMART AI CHAT
# ========================
elif menu == "Smart Chat":
    st.header("🤖 Smart AI Heart Assistant")

    user_input = st.text_input("Ask your health question")

    if st.button("Ask") and user_input:
        profile = data["profile"]

        prompt = f"""
        You are CardioCareBot.

        Patient Profile:
        {profile}

        Give safe, personalized heart health advice.
        If emergency symptoms appear, warn clearly.

        Question: {user_input}
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        st.write("🤖", response.text)

# ========================
# EMERGENCY SYSTEM
# ========================
elif menu == "Emergency & Tracker":
    st.header("🚨 Smart Emergency System")

    symptom = st.text_input("Enter symptoms")

    if symptom:
        danger_keywords = ["chest pain", "breathlessness", "fainting", "sweating"]

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"""
            Check if the following symptoms indicate heart emergency.
            Symptoms: {symptom}
            If emergency, explain briefly.
            """
        )

        if any(word in symptom.lower() for word in danger_keywords):
            st.error("🚨 SEEK IMMEDIATE MEDICAL HELP")
        else:
            st.success("No major emergency detected")

        st.write(response.text)

# ========================
# RISK SCORE
# ========================
elif menu == "Risk Score":
    st.header("❤️ Heart Risk Score")

    age = st.number_input("Age", 1, 120)
    smoker = st.checkbox("Smoker")
    diabetes = st.checkbox("Diabetes")
    hypertension = st.checkbox("Hypertension")
    cholesterol = st.checkbox("High Cholesterol")

    if st.button("Calculate Risk"):
        score = 0

        if age > 50: score += 2
        if smoker: score += 2
        if diabetes: score += 2
        if hypertension: score += 2
        if cholesterol: score += 2

        if score <= 2:
            st.success(f"Low Risk ({score}/10)")
        elif score <= 6:
            st.warning(f"Moderate Risk ({score}/10)")
        else:
            st.error(f"High Risk ({score}/10) - Consult Doctor")

# ========================
# REPORT ANALYZER
# ========================
elif menu == "Report Analyzer":
    st.header("📄 AI Report Summary")
    st.info("Upload ECG, blood report, or discharge summary")

    uploaded_file = st.file_uploader(
        "Upload Report Image",
        type=["png", "jpg", "jpeg"]
    )

    report_text = st.text_area("OR Paste Report Text")

    if st.button("Analyze"):

        if uploaded_file:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Report", use_container_width=True)

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                    "Extract and summarize medical information from this report image in simple language. Highlight risks and advice.",
                    image
                ]
            )
            st.write(response.text)

        elif report_text:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"""
                Summarize this medical report in simple language.
                Highlight risks and lifestyle advice.

                Report:
                {report_text}
                """
            )
            st.write(response.text)

        else:
            st.warning("Please upload image or paste text.")

# ========================
# REMINDERS
# ========================
elif menu == "Reminders":
    st.header("⏰ Medicine Reminder")

    med = st.text_input("Medicine Name")
    time = st.time_input("Time")

    if st.button("Add Reminder"):
        data["medicines"].append(
            {"medicine": med, "time": time.strftime("%H:%M")}
        )
        save_data(data)
        st.success("Reminder Added")

    st.subheader("📋 Your Reminders")

    if data["medicines"]:
        for r in data["medicines"]:
            st.write(f"💊 {r['medicine']} — {r['time']}")
    else:
        st.info("No reminders added yet")

# ========================
# DAILY TIPS
# ========================
elif menu == "Daily Tips":
    st.header("🌿 Daily Heart Health Tip")

    tips = [
        "Reduce salt intake.",
        "Walk 30 minutes daily.",
        "Avoid oily food.",
        "Take medicines regularly.",
        "Manage stress.",
        "Drink enough water.",
        "Sleep at least 7 hours.",
        "Avoid smoking and alcohol."
    ]

    if st.button("Get Tip"):
        st.success(random.choice(tips))