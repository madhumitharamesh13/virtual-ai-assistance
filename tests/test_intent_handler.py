from src.intent_handler import analyze_input

def test_greeting_intent():
    result = analyze_input("hello")
    assert result["intent"] == "greeting"

def test_calculator_intent():
    result = analyze_input("calculate 15 - 6")
    assert result["intent"] == "calculator"

def test_ai_concept_intent():
    result = analyze_input("explain machine learning")
    assert result["intent"] == "ai_concept"

def test_unknown_intent():
    result = analyze_input("randomxyz")
    assert result["intent"] == "unknown"