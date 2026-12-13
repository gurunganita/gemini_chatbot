# Gemini Chatbot

## Level 1: First Gemini API Request

**File:** 01_hello.py

### What I did
In this level, I created a simple Python program to connect with the Gemini API. The program takes a question from the user, sends it to Gemini and displays the response in the terminal.

I also printed the interaction ID and status returned by the API.

### What I learned
- How to connect Python with the Gemini API.
- How to use the Google Gen AI SDK.
- How to take input from the user using input().
- How to send a prompt using client.interactions.create().
- How to display the response using interaction.output_text.

### Problem I faced
While running the program for the first time, I got a ModuleNotFoundError because the dotenv module was not installed.

I fixed this by activating my virtual environment and installing python-dotenv.

### Result
The program is running successfully. I tested it by asking a question in the terminal and received a response from Gemini.