import json
import random
import re

with open('intents.json') as file:
    data = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()
    for intent in data['intents']:
        for pattern in intent['patterns']:
            if re.search(r'\b' + re.escape(pattern.lower()) + r'\b', user_input):
                return random.choice(intent['responses'])
    return "I'm sorry, I didn't understand that. Can you please rephrase?"
