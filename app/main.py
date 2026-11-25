import os
import tempfile
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from groq import APIError

from agent.sales_agent import generate_sales_response
from agent.lead_scoring import calculate_lead_score
from analytics.sentiment import analyze_sentiment

from integrations.crm import save_lead
from integrations.scheduler import book_appointment

from fastapi import UploadFile, File
from voice.stt import transcribe_audio
from voice.tts import generate_voice

from memory.cvmemory import (
    initialize_memory,
    save_message,
    get_history
)

# 1. Initialize FastAPI application
app = FastAPI(
    title="Autonomous AI Sales Agent",
    description="AI-powered sales conversation backend",
    version="1.0.0"
)

# 2. Initialize database when application starts
@app.on_event("startup")
def startup():
    initialize_memory()

# 3. Customer request model
class ChatRequest(BaseModel):
    customer_id: str
    message: str

# 4. Customer response model
class ChatResponse(BaseModel):
    customer_id: str
    response: str
    timestamp: str
    lead_score: int
    lead_status: str
    sentiment: str

# 5. Appointment request model
class BookingRequest(BaseModel):
    customer_id: str
    appointment_time: str

# 6. Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Autonomous AI Sales Agent",
        "status": "Running"
    }

# 7. Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

# 8. Main customer conversation endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        # Retrieve previous conversation
        history = get_history(request.customer_id)

        # Generate AI response
        ai_response = generate_sales_response(
            request.message,
            history
        )

        # Calculate lead score
        lead = calculate_lead_score(request.message)

        # Analyze customer sentiment
        sentiment = analyze_sentiment(request.message)

        # Save customer message
        save_message(
            request.customer_id,
            "user",
            request.message
        )

        # Save AI response
        save_message(
            request.customer_id,
            "assistant",
            ai_response
        )

        # Save lead into CRM
        save_lead(
            request.customer_id,
            lead["score"],
            lead["status"],
            sentiment
        )

        # Return final response
        return ChatResponse(
            customer_id=request.customer_id,
            response=ai_response,
            timestamp=datetime.now().isoformat(),
            lead_score=lead["score"],
            lead_status=lead["status"],
            sentiment=sentiment
        )

    except APIError as error:
        print("Groq API Error:", error)
        raise HTTPException(
            status_code=503,
            detail="Groq AI provider is temporarily unavailable"
        )

    except Exception as error:

        print("Application Error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Internal application error"
        )

# 9. Appointment booking endpoint
@app.post("/book")
def create_booking(request: BookingRequest):

    try:

        result = book_appointment(
            request.customer_id,
            request.appointment_time
        )

        return {
            "customer_id": request.customer_id,
            "message": result
        }

    except Exception as error:

        print("Booking Error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Appointment booking failed"
        )

#10 : Voice chat

@app.post("/voice-chat")
def voice_chat(
    customer_id: str,
    audio: UploadFile = File(...)
):

    try:

        # Save uploaded audio temporarily
        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as temp:

            temp.write(audio.file.read())
            audio_path = temp.name

        # Convert speech to text
        message = transcribe_audio(audio_path)

        # Retrieve conversation history
        history = get_history(customer_id)

        # Generate AI response
        ai_response = generate_sales_response(
            message,
            history
        )

        # Save conversation
        save_message(customer_id, "user", message)
        save_message(customer_id, "assistant", ai_response)

        # Lead qualification
        lead = calculate_lead_score(message)
        sentiment = analyze_sentiment(message)

        save_lead(
            customer_id,
            lead["score"],
            lead["status"],
            sentiment
        )

        # Generate voice response
        os.makedirs("data", exist_ok=True)

        audio_output = generate_voice(
            ai_response,
            "data/response.mp3"
        )

        return {
            "recognized_text": message,
            "response": ai_response,
            "lead_score": lead["score"],
            "lead_status": lead["status"],
            "sentiment": sentiment,
            "audio_file": audio_output
        }

    except Exception as error:

        print("Voice Error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Voice processing failed"
        )

    finally:
        if "audio_path" in locals() and os.path.exists(audio_path):
            os.remove(audio_path)