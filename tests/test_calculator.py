from src.calculator import (
    add,
    subtract,
    multiply,
    divide
)

def test_calculator():
    assert add(10,5) == 15

    assert subtract(10,5) == 5

    assert multiply(10,5) == 50

    assert divide(10,5) == 2

    try:
       assert divide(10,0)

    except ValueError:
       print("Division by zero handled successfully!")

    else:
      assert False, "Expected ValueError was not raised."

    print("All calculator tests passed!")

test_calculator()