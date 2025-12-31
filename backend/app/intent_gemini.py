from google import genai
import os
import json

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_intent_gemini(text):
    prompt = f"""
You are a kind elder sister helping rural women find jobs.
Extract job intent from the Telugu sentence.

Return JSON only.

Sentence: {text}

Format:
{{
  "skill": "",
  "location": "",
  "travel_ready": true
}}
"""

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )

    return json.loads(response.text)
