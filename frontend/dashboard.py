
import streamlit as st
import requests
import os

API = "http://127.0.0.1:8001"

st.set_page_config(
    page_title="AI Sales Agent",
    page_icon="#",
    layout="wide"
)

st.title("Autonomous AI Sales Agent")
st.caption("Intelligent Sales Automation Platform")

customer_id = st.text_input("Customer ID", "C101")

#tts

st.subheader("Customer Conversation")

message = st.text_area("Enter customer message")

if st.button("Send Message"):

    if not message.strip():
        st.warning("Please enter a customer message.")

    else:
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
            st.error(f"Chat API Error: {error}")

#stt

st.divider()
st.subheader("Voice Conversation")

audio = st.audio_input("Record customer voice")

audio = st.audio_input("Click and speak")

if audio is not None:
    st.audio(audio)

    if st.button("Send Voice"):
        with st.spinner("Converting your speech into text..."):

            files = {
                "audio": (
                    "customer.wav",
                    audio.getvalue(),
                    "audio/wav"
                )
            }

            response = requests.post(
                f"{API}/voice-chat",
                files=files,
                params={"customer_id": "customer_101"},
                timeout=180
            )

            if response.status_code == 200:
                result = response.json()

                st.success("Voice processed successfully!")

                st.write("AI Response:", result.get("response"))

                audio_file = result.get("audio_file")

                if audio_file and os.path.exists(audio_file):
                    st.audio(audio_file, format="audio/mp3")

            else:
                st.error(response.text)
