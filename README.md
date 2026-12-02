Virtual AI Assistant (Mini Alexa)

Project Overview

Virtual AI Assistant is a terminal-based conversational assistant developed using Python. It uses rule-based logic, keyword detection, and pattern matching to understand user commands and provide appropriate responses.

The project demonstrates fundamental concepts of Artificial Intelligence, Machine Learning, and Deep Learning through simple Python implementations.

Features

1. Greeting & Personalization – Greets users and remembers their names during the session.
2. Date & Time – Displays the current date and time.
3. Calculator – Performs addition, subtraction, multiplication, and division.
4. Content Generator – Generates random motivational quotes, jokes, and interesting facts.
5. Number Guessing Game – Allows users to play a number guessing game.
6. Help Menu – Displays available commands and their descriptions.
7. Activity Recommendations – Suggests activities based on the time of day.
8. AI Concept Explanations – Explains basic AI, ML, and DL concepts.
9. Perceptron Demonstration – Demonstrates inputs, weights, bias, and activation using a simplified perceptron.
10. Unknown Query Handling – Provides friendly responses to unsupported commands.
11. Graceful Exit – Terminates the assistant properly.

Technologies Used

- Python 3
- Regular Expressions ("re")
- Random Module
- Datetime Module
- Object-Oriented Programming
- Rule-Based Logic
- Pattern Matching

Project Structure

The project follows a modular Python structure, separating functionalities into individual source files and maintaining automated tests in the "tests" directory.

Installation and Execution

1. Clone the Repository

git clone https://github.com/madhumitharamesh13/virtual-ai-assistance.git

2. Navigate to the Project Directory

cd virtual-ai-assistant

3. Create a Virtual Environment

python -m venv .venv

4. Activate the Virtual Environment

Windows:

.venv\Scripts\activate

5. Install Dependencies

pip install -r requirements.txt

6. Run the Application

python -m src.main

Sample Commands

Command| Function
"hello"| Greet the assistant
"date"| Display current date
"time"| Display current time
"calculate 12 + 8"| Perform calculation
"quote"| Generate a motivational quote
"joke"| Generate a random joke
"fact"| Display an interesting fact
"game"| Start number guessing game
"recommend"| Get activity recommendation
"explain machine learning"| Explain an AI concept
"perceptron"| Run perceptron demonstration
"help"| Display help menu
"exit"| Close the assistant

AI, ML and DL Concepts Demonstrated

- Artificial Intelligence: Rule-based decision-making and intent recognition.
- Machine Learning: Conceptual classification and recommendation logic.
- Deep Learning: Simplified perceptron demonstrating an artificial neuron, weights, bias, and activation function.

These are educational demonstrations and do not involve training real machine learning or deep learning models.

Testing

Testing

The project includes automated tests using pytest to verify individual functionalities and application behavior.

- Automated Testing: 35 tests passing.
- Manual Testing: 20 test cases documented and successfully executed.
- Test Coverage: Core functionalities, input validation, error handling, session management and AI/ML/DL demonstrations.

The manual testing report is available at:

"test_results/manual_testing.md"

To execute automated tests:

pytest -v

Project Information

- Organization: Nexbridge Technologies
- Program: AI Internship Program
- Project: Virtual AI Assistant (Mini Alexa)
- Track: Artificial Intelligence – Beginner Level

Conclusion

This project provides practical experience in Python programming, modular application development, rule-based systems, and introductory AI/ML/DL concepts through an interactive terminal-based assistant.