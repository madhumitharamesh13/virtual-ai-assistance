import random

QUOTES = [
    "Believe you can and you're halfway there.",
    "Great things are done by a series of small things brought together.",
    "Success is the sum of small efforts repeated day in and day out."
]


JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? Because it left its Windows open!",
    "Why do Python programmers wear glasses? Because they cannot C!"
]


FACTS = [
    "Python was created by Guido van Rossum.",
    "The human brain contains approximately 86 billion neurons.",
    "Honey never spoils when stored properly."
]

def get_random_quote():
    # Return a random motivational quote
    return random.choice(QUOTES)

def get_random_joke():
    # Return a random joke
    return random.choice(JOKES)

def get_random_fact():
    # Return a random fact
    return random.choice(FACTS)