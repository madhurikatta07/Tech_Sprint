import firebase_admin
from firebase_admin import messaging, credentials

cred = credentials.Certificate("path/to/firebase-cred.json")
firebase_admin.initialize_app(cred)

def send_voice_alert(token, audio_url):
    message = messaging.Message(
        notification=messaging.Notification(
            title="Voice Bridge",
            body="Mee kosam new farm job dorikindi!"
        ),
        token=token
    )
    messaging.send(message)

