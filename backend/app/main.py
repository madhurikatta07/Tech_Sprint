from fastapi import FastAPI
from twilio.twiml.voice_response import VoiceResponse
from app.stt_local import speech_to_text
from app.intent_gemini import extract_intent_gemini
from app.job_search import search_jobs
from app.response_builder import build_response
from app.tts_local import speak
from app.firebase_notify import send_voice_alert
from fastapi import FastAPI
from app.ivr import router as ivr_router

app = FastAPI()

app.include_router(ivr_router)

@app.get("/voice-chat/")
def voice_chat():
    text = speech_to_text()
    intent = extract_intent_gemini(text)
    jobs = search_jobs(intent)
    response_text = build_response(jobs)
    speak(response_text)
    user_fcm_token = "USER_MOBILE_TOKEN"
    send_voice_alert(user_fcm_token)
    response = VoiceResponse()
    response.say(
        "Mee kosam tailoring job Hyderabad lo dorikindi. Salary 12000 rupayalu.",
        language="te-IN"
    )

    return {
        "heard_text": text,
        "intent": intent,
        "response": str(response)
    }




from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class VoiceInput(BaseModel):
    text: str

@app.post("/analyze-voice/")
def analyze_voice(data: VoiceInput):
    text = data.text.lower()

    if "pani" in text or "job" in text:
        response = "Mee daggara lo cleaning job undi"
    else:
        response = "Dayachesi job gurinchi matladandi"

    return {
        "response": response
    }
