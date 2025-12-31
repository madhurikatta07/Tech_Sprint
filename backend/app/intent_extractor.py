def extract_intent(text):
    text = text.lower()

    skill = "any"
    location = "any"

    if "tailor" in text or "tailoring" in text:
        skill = "Tailoring"
    elif "farm" in text:
        skill = "Farm Work"
    elif "tiffin" in text:
        skill = "Tiffin Center"

    cities = ["hyderabad", "kurnool", "vijayawada", "guntur"]
    for city in cities:
        if city in text:
            location = city.capitalize()

    return {
        "skill": skill,
        "location": location
    }
