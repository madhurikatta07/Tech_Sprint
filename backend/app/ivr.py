from fastapi import FastAPI, Request
from twilio.twiml.voice_response import VoiceResponse, Gather

app = FastAPI()

@app.post("/ivr")
async def ivr_menu(request: Request):
    response = VoiceResponse()

    gather = Gather(
        num_digits=1,
        action="/ivr/choice",
        method="POST"
    )

    gather.say(
        "Namaste akka. "
        "Pani vinali ante rendu nokkandi. "
        "Aapali ante okati nokkandi.",
        language="te-IN"
    )

    response.append(gather)

    # If no input
    response.say(
        "Mee response raledu. Malli call cheyyandi.",
        language="te-IN"
    )

    return str(response)
@app.post("/ivr/choice")
async def ivr_choice(request: Request):
    form = await request.form()
    digit = form.get("Digits")

    response = VoiceResponse()

    if digit == "1":
        response.say(
            "Dhanyavadalu akka. Mimmalni malli kalustanu.",
            language="te-IN"
        )
        response.hangup()

    elif digit == "2":
        response.say(
            "Mee kosam tailoring pani Hyderabad lo undi. "
            "Jabbu jeetham pannendu vela rupayalu.",
            language="te-IN"
        )
        response.redirect("/ivr")

    else:
        response.say(
            "Mee nokku ardam kaaledu. Malli prayatninchandi.",
            language="te-IN"
        )
        response.redirect("/ivr")

    return str(response)

