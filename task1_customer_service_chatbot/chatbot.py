import json

with open("intents.json", "r") as f:
    intents = json.load(f)

def get_response(message):
    message = message.lower()
    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern.lower() in message:
                return intent["responses"][0]
    return "Sorry, I didn't understand that. Please rephrase your question."
