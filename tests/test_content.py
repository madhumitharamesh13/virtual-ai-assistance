from src.content import (
    get_random_fact,
    get_random_joke,
    get_random_quote
)

def test_content():
    quote = get_random_quote()
    joke = get_random_joke()
    fact = get_random_fact()

    assert isinstance(quote, str)
    assert isinstance(joke, str)
    assert isinstance(fact, str)

    assert len(quote) > 0
    assert len(joke) > 0
    assert len(fact) > 0

    print("Quote:", quote)
    print("Joke:", joke)
    print("Fact:", fact)

    print("All content tests passed!")

test_content()