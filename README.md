AI Exam Grader (Python)

This is a simple Python project that automatically grades student answers using an AI model.
The script compares student answers with model answers based on meaning and correctness and returns a score and short feedback for each answer.


How it works

The program reads questions and model answers from a text file and student answers from another text file.
Each question is sent to the AI together with the model answer and the student answer.
The AI evaluates the response and returns a score and feedback which are printed in the terminal.


Files

main.py – main Python script that performs grading
.gitignore – ignores unnecessary files
.gitattributes – Git configuration file


How to run

Install the required library:
pip install openai
Run the program:
python main.py
Notes
Do not share your API key publicly.
Use environment variables to store the API key securely.


Author

Beginner Python project for learning file handling, regular expressions, and API usage.
