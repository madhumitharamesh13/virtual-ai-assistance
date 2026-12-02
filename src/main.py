from src.greetings import get_greeting

from src.datetime_utils import (
    get_current_date,
    get_current_time,
    get_current_datetime
)

from src.calculator import (
    add,
    subtract,
    multiply,
    divide
)

from src.content import (
    get_random_fact,
    get_random_joke,
    get_random_quote
)

from src.number_game import play_number_game

from src.intent_handler import analyze_input

from src.ai_concepts import (
    explain_ai_concept,
    demonstrate_perceptron,
    get_available_concepts
)

from src.activity_recommender import (
    recommend_activity,
    get_available_categories
)

from src.help_menu import show_help

from src.session import session

import re

def display_welcome():

    # Display the welcome screen and capture the user's name 

    print("\n" + "=" * 50)
    print("VIRTUAL AI ASSISTANT - MINI ALEXA")
    print("=" * 50)

    print(get_greeting())

    name = input("\nWhat should I call you?\n").strip()

    if name:
        session.set_user_name(name)
        print(f"Nice to meet you, {session.get_user_name()}!")

    print("\nType 'help' to see available commands.")
    print("Type 'exit' to close the assistant.")


def handle_datetime(text):

    # Handle user requests for the current date and time

    if "date" in text or "today" in text or "day" in text:
        if "time" in text:
            print(get_current_datetime())
        else:
            print(get_current_date())

    elif "time" in text:
        print(get_current_time())

def handle_calculator(text):

    # Process arithmetic requests and display the calculation result

    analysis = analyze_input(text)
    entities = analysis["entities"]
    numbers = entities["numbers"]
    operation = entities.get("operation")

    if len(numbers) < 2:
        print("Please provide two numbers.")
        return

    a = float(numbers[0])
    b = float(numbers[1])

    try:
        if operation == "addition":
            result = add(a,b)
        elif operation == "subtraction":
            result = subtract(a,b)
        elif operation == "multiplication":
            result = multiply(a,b)
        elif operation == "division":
            result = divide(a,b)
        else:
            print("Please specify a valid mathematical operation.")
            return
        print(f"Result: {result}")

    except ValueError as error:
        print(f"Calculation error: {error}")

def handle_content(text):

    # Handle requests for jokes, facts, or motivational quotes

    if "joke" in text:
        print(get_random_joke())
    elif "fact" in text:
        print(get_random_fact())
    elif "quote" in text:
        print(get_random_quote())
    else:
        print("Please request a joke,fact or motivational quote.")

def handle_ai_concept(text):

    # Extract and explain the requested AI concept 

    concept = text.lower().strip()
    phrases = [
        "explain","what is","what are","tell me about","define","information about"
    ]

    for phrase in phrases:
        concept = concept.replace(phrase,"")

    concept = concept.strip(" ?.!")

    if not concept:
        print("Available AI concepts:")
        print(",".join(get_available_concepts()))
        return

    print(explain_ai_concept(concept))

def handle_perceptron():

    # Demonstrate the perceptron training and predictions

    result = demonstrate_perceptron()

    print("\nPERCEPTRON DEMONSTRATION")
    print("-" * 35)

    print("Training results: ",result["training"])

    for item in result["predictions"]:

        print(
            f"Input: {item['input']} |"
            f"Expected: {item['expected']} |"
            f"Predicted: {item['predicted']}"
        ) 

def handle_activity(text):

    # Recommend an activity based on the selected category
    
    categories = get_available_categories()

    selected_category = None

    for category in categories:
        if category.lower() in text.lower():
            selected_category = category
            break
        
    print(recommend_activity(selected_category))

def process_command(user_input):

    # Analyze and execute the user's command based on the detected intent

    user_input = user_input.strip()
    
    if not user_input:
        print("Please enter a command.")
        return True
            
    analysis = analyze_input(user_input)
    
    intent = analysis["intent"]
    text = user_input.lower().strip()

    if intent == "exit":

        return False

    elif intent == "greeting":

        name = session.get_user_name()

        if name:
            print(f"Hello, {name}! How can I help you?")
        else:
            print(get_greeting())

    elif intent == "datetime":

        handle_datetime(text)

    elif intent == "calculator":

        handle_calculator(text)

    elif intent == "content":

        handle_content(text)

    elif intent == "number_game":

        play_number_game()

    elif intent == "help":

        show_help()

    elif intent == "ai_concept":

        handle_ai_concept(text)

    elif intent == "perceptron":

        handle_perceptron()

    elif intent == "activity":

        handle_activity(text)

    else:

        print(
            "Sorry, I didn't understand that command.\n"
            "Type 'help' to see available commands."
        )

    return True

    

def main():

    # Run the main Virtual AI Assistant application loop

    display_welcome()
    running = True

    while(running):
        try:
            user_input = input("\nYou:")
            running = process_command(user_input)
        except KeyboardInterrupt:

            print("'\nSession interrupted.")
            running = False

        except Exception as error:

            print(f"An error occured: {error}")

    name = session.get_user_name()

    if name:
        print(f"\nGoodbye, {name}! Have a great day.")
    else:
        print("\nThank you for using Virtual AI Assistant!")

    session.clear_session()


if __name__ == "__main__":
    main()