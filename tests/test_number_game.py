from unittest.mock import patch
from src.number_game import play_number_game

def test_correct_guess():

    with patch("builtins.input", side_effect=["5"]):
        with patch('random.randint', return_value=5):
            play_number_game()

    print("Correct guess test passed!")

def test_invalid_input():

    with patch("builtins.input",side_effect = ["abc","5"]):
        with patch("random.randint",return_value = 5):
            play_number_game()

    print("Invalid input test_passed!")

def test_wrong_guess():
    with patch("builtins.input",side_effect = ["3","7","2"]):
        with patch("random.randint",return_value = 5):
            play_number_game()

    print('Wrong guess test passed!')

test_correct_guess()
test_invalid_input()
test_wrong_guess()