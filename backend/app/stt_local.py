import speech_recognition as sr

def speech_to_text():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Speak now (Telugu)...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="te-IN")
        return text
    except sr.UnknownValueError:
        return "Sorry, could not understand audio"
    except sr.RequestError:
        return "Speech service error"
