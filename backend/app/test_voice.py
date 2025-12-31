from stt_local import speech_to_text
from intent_gemini import extract_intent_gemini
from job_search import search_jobs
from response_builder import build_response
from tts_local import speak

print("🎤 Speak now...")

text = speech_to_text()

print("Heard:", text)

intent = extract_intent_gemini(text)
print("Intent:", intent)

jobs = search_jobs(intent)

response = build_response(jobs)
print("Response:", response)

speak(response)
