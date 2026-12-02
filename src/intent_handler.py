import re

# Supported intent keywords

INTENT_KEYWORDS = {
        "exit": [
        "exit", "quit", "goodbye",
        "stop assistant", "close assistant"
    ],

    "greeting": [
        "hello", "hi", "hey", "good morning",
        "good afternoon", "good evening"
    ],

    "datetime": [
        "time", "date", "day", "today",
        "current time", "current date"
    ],

    "calculator": [
        "calculate", "add", "subtract", "multiply",
        "divide", "plus", "minus", "times",
        "sum", "product"
    ],

    "number_game": [
        "number game", "guessing game",
        "play game", "guess the number"
    ],

    "help": [
        "help", "what can you do",
        "show commands", "menu"
    ],

    "perceptron": [
        "perceptron", "perceptron demo",
        "demonstrate perceptron",
        "train perceptron"
    ],

    "activity": [
        "recommend activity",
        "recommend an activity",
        "suggest activity",
        "suggest an activity",
        "recommend something",
        "suggest something",
        "what should i do",
        "activity recommendation",
        "i am bored",
        "give me an activity",
        "suggest an activity for me"
    ],

    "ai_concept": [
        "explain", "what is", "what are",
        "define", "tell me about",
        "information about"
    ],

    "content": [
        "joke", "tell me a joke",
        "fact", "tell me a fact",
        "quote", "motivational quote",
        "random quote"
    ]
}


# Common words to ignore during keyword extraction

STOP_WORDS = {
    "a", "an", "the", "is", "am", "are",
    "was", "were", "i", "me", "my",
    "you", "your", "please", "can",
    "could", "would", "do", "does",
    "to", "for", "of", "in", "on",
    "and", "or", "it", "this", "that"
}

def extract_keywords(text):
    words = re.findall(
        r"\b[a-zA-Z]+\b",text.lower()
    )

    keywords = [
        word

        for word in words
        if word not in STOP_WORDS
    ]

    return keywords

def extract_entities(text):
    entities = {}

    # Extract numerical values

    numbers = re.findall(
        r"\d+(?:\.\d+)?",text
    )

    entities["numbers"] = numbers

    # Extract mathematical operators

    operators = {
        "addition": ["add","plus","+"],
        "subtraction": ["subtract",",minus","-"],
        "multiplication": ["multiply","times","*"],
        "division": ["divide","divided",'/']
    }

    for operation,symbols in operators.items():

        if any(symbol in text.lower() for symbol in symbols):
            entities["operation"] = operation
            break

    return entities

def detect_intent(text):
    text_lower = text.lower().strip()

    if not text_lower:
        return "unknown"

    for intent,keywords in INTENT_KEYWORDS.items():
        for keyword in keywords:
            if re.search(
                        r"\b" + re.escape(keyword) + r"\b",
                        text_lower):
                return intent

    return "unknown"

def analyze_input(text):
    return{
        "original": text,
        "intent": detect_intent(text),
        "keywords": extract_keywords(text),
        "entities": extract_entities(text)
    }