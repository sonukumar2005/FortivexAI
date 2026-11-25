
import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Sales Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("Autonomous AI Sales Agent")
st.caption("Intelligent Sales Automation Platform")

customer_id = st.text_input(
    "Customer ID",
    "C101"
)

st.subheader("Customer Conversation")

message = st.text_area(
    "Enter customer message"
)

if st.button("Send Message"):

    try:
        response = requests.post(
            f"{API}/chat",
            json={
                "customer_id": customer_id,
                "message": message
            },
            timeout=90
        )

        response.raise_for_status()
        result = response.json()

        st.success(result["response"])

        c1, c2, c3 = st.columns(3)

        c1.metric("Lead Score", result["lead_score"])
        c2.metric("Lead Status", result["lead_status"])
        c3.metric("Sentiment", result["sentiment"])

    except requests.RequestException as error:
        st.error(str(error))

st.divider()

st.subheader("Voice Conversation")

audio = st.audio_input("Record customer voice")

if st.button("Process Voice") and audio:

    try:
        response = requests.post(
            f"{API}/voice-chat",
            params={"customer_id": customer_id},
            files={
                "audio": (
                    "customer.wav",
                    audio.getvalue(),
                    "audio/wav"
                )
            },
            timeout=180
        )

        response.raise_for_status()
        result = response.json()

        st.write("Recognized:", result["recognized_text"])
        st.success(result["response"])

        st.metric("Lead Score", result["lead_score"])
        st.write("Lead Status:", result["lead_status"])
        st.write("Sentiment:", result["sentiment"])

        with open(result["audio_file"], "rb") as file:
            st.audio(file.read(), format="audio/mp3")

    except Exception as error:
        st.error(str(error))

st.divider()

st.subheader("Appointment Booking")

appointment = st.text_input(
    "Appointment Date and Time",
    placeholder="2026-11-26 11:00"
)

if st.button("Book Appointment"):

    try:
        response = requests.post(
            f"{API}/book",
            json={
                "customer_id": customer_id,
                "appointment_time": appointment
            },
            timeout=15
        )

        response.raise_for_status()
        st.success(response.json()["message"])

    except Exception as error:
        st.error(str(error))