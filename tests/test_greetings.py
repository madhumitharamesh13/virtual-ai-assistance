from src.greetings import get_greeting

def test_get_greeting():

    message = get_greeting()

    assert isinstance(message,str)
    assert len(message) > 0
    assert "Virtual AI Assistant" in message

    print("All greeting tests passed!")

test_get_greeting()