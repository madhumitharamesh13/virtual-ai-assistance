Virtual AI Assistant – Manual Testing Report

Organization: Nexbridge Technologies
Project: Virtual AI Assistant (Mini Alexa)
Testing Type: Manual Functional Testing
Total Test Cases: 20

1. Testing Objective

To verify that the Virtual AI Assistant satisfies the functional requirements defined in the PRD, handles invalid inputs gracefully and operates without unexpected crashes.

2. Test Cases

TC-01: Application Startup

- Feature: Application initialization
- Test Input: Launch using "python -m src.main".
- Expected Result: Application starts successfully, displays the welcome message and requests the user's name.
- Actual Result: Application started successfully, displayed the welcome message and requested the user's name.
- Status: PASS

TC-02: Name Capture

- Feature: Session management
- Test Input: Enter "Madhumitharamesh" when prompted.
- Expected Result: Assistant stores the name and displays a personalized greeting.
- Actual Result: Successfully captured the user's name and displayed a personalized greeting.
- Status: PASS

TC-03: Session Personalization

- Feature: User session
- Test Input: Enter two different commands that support personalized responses, such as "hello" and "recommend an activity".
- Expected Result: Assistant correctly reuses the stored name.
- Actual Result: Assistant successfully reused the stored name when responding to both commands.
- Status: PASS

TC-04: Date Reporting

- Feature: Date and time
- Test Input: "What is today's date?"
- Expected Result: Displays the current system date.
- Actual Result: Successfully displayed the current system date.
- Status: PASS

TC-05: Time Reporting

- Feature: Date and time
- Test Input: "What time is it?"
- Expected Result: Displays the current system time.
- Actual Result: Successfully displayed the current system time.
- Status: PASS

TC-06: Calculator – Addition

- Feature: Calculator
- Test Input: "calculate 12 + 8"
- Expected Result: Displays "20".
- Actual Result: Successfully calculated 12 + 8 and displayed "20.0".
- Status: PASS

TC-07: Calculator – Subtraction

- Feature: Calculator
- Test Input: "calculate 15 - 7"
- Expected Result: Displays "8".
- Actual Result: Successfully calculated 15 - 7 and displayed "8.0".
- Status: PASS

TC-08: Calculator – Multiplication

- Feature: Calculator
- Test Input: "calculate 6 * 4"
- Expected Result: Displays "24".
- Actual Result: Successfully calculated 6 * 4 and displayed "24.0".
- Status: PASS

TC-09: Calculator – Division

- Feature: Calculator
- Test Input: "calculate 20 / 4"
- Expected Result: Displays "5".
- Actual Result: Successfully calculated 20 / 4 and displayed "5.0".
- Status: PASS

TC-10: Calculator – Division by Zero

- Feature: Error handling
- Test Input: "calculate 5 / 0"
- Expected Result: Displays a friendly calculation error without crashing.
- Actual Result: Handled division by zero gracefully without crashing the application.
- Status: PASS

TC-11: Calculator – Invalid Numeric Input

- Feature: Input validation
- Test Input: "calculate abc + 5"
- Expected Result: Handles invalid numeric input gracefully without terminating the application.
- Actual Result: Handled invalid numeric input gracefully without terminating the application.
- Status: PASS

TC-12: Random Content Generation

- Feature: Entertainment
- Test Input: Request jokes, quotes and facts at least five times each.
- Expected Result: Valid responses are returned, with at least two different items observed in each category.
- Actual Result: Successfully generated valid jokes, quotes and facts, with multiple different responses observed in each category.
- Status: PASS

TC-13: Number Guessing – Higher/Lower Feedback

- Feature: Number guessing game
- Test Input: Start the game and enter guesses on both sides of the target number, where possible.
- Expected Result: Displays correct higher/lower hints.
- Actual Result: Successfully displayed appropriate higher/lower hints based on the entered guesses.
- Status: PASS

TC-14: Number Guessing – Attempt Limit

- Feature: Game validation
- Test Input: Start a game and exhaust the allowed attempts using incorrect guesses.
- Expected Result: Game ends within the configured attempt limit and displays the appropriate outcome.
- Actual Result: Game ended within the configured attempt limit and displayed the appropriate outcome.
- Status: PASS

TC-15: Help Menu

- Feature: Help functionality
- Test Input: "help"
- Expected Result: Displays all supported commands and their descriptions.
- Actual Result: Successfully displayed the supported commands and their descriptions.
- Status: PASS

TC-16: Unknown Command

- Feature: Unknown-query handling
- Test Input: "asdkfj"
- Expected Result: Displays a friendly fallback message for unknown commands and continues running.
- Actual Result: Displayed a friendly fallback message for the unknown command and continued running.
- Status: PASS

TC-17: Empty Input Validation

- Feature: Input validation
- Test Input: Press Enter without typing anything; separately enter spaces only.
- Expected Result: Displays an appropriate validation message and remains operational.
- Actual Result: Successfully handled empty and whitespace-only inputs with appropriate validation messages.
- Status: PASS

TC-18: Graceful Exit

- Feature: Session termination
- Test Input: "exit", followed by another session testing "quit" or another supported exit variation.
- Expected Result: Displays a goodbye message and terminates gracefully.
- Actual Result: Successfully handled exit commands, displayed a goodbye message and terminated gracefully.
- Status: PASS

TC-19: Rule-Based Activity Recommendation

- Feature: AI decision-making
- Test Input: Request recommendations at different times of day or using different supported categories.
- Expected Result: Provides recommendations according to the implemented rules.
- Actual Result: Successfully provided activity recommendations according to the implemented rules.
- Status: PASS

TC-20: Perceptron Demonstration

- Feature: Deep learning concept demonstration
- Test Input: Run the perceptron demonstration.
- Expected Result: Displays training/prediction results and produces binary outputs ("0" or "1").
- Actual Result: Successfully executed the perceptron demonstration, displaying training/prediction results with binary outputs ("0" or "1").
- Status: PASS

3. Testing Summary

- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Blocked: 0
- Not Executed: 0

4. Testing Conclusion

The manual testing report covers application initialization, session management, date and time reporting, arithmetic operations, entertainment features, game functionality, input validation, graceful termination and AI/ML/DL demonstrations.

All 20 documented test cases passed during manual functional testing, with no failures or blocked cases.

Note: Automated pytest results are maintained separately in the project's "tests/" directory.