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

## Level 2: Chat Loop with Memory

File: `02_chat_loop.py`

### What I did
In this level, I created a chatbot that allows users to have a continuous conversation with Gemini. It remembers previous messages using the `previous_interaction_id`. I also added commands to reset the conversation and exit the chatbot.

### What I learned
- How to use a while loop to keep a chatbot running.
- How to maintain conversation memory using `previous_interaction_id`.
- How to store and reuse an interaction ID.
- How to handle empty user input.
- How to reset a conversation.
- How to use try-except to handle API errors.

### Problem I faced
At first, I used commands like `reset` and `/exit` instead of the correct commands `/reset` and `exit`. I learned that commands must match the conditions written in the program.

### ResultResult
The chatbot is running successfully. I tested conversation memory by telling Gemini my name and asking for it again. I also tested the reset and exit commands.


## Level 3: Persona and Settings

File: `03_persona.py`

### What I did

In this level, I created a property assistant using Gemini's system instruction and generation settings. The assistant answers questions about buying and renting homes, keeps its answers short, and politely declines unrelated questions.

I also tested different thinking levels (`low` and `high`) using the same question.

### System Instruction Versions

**Version 1 – Basic instruction**

I started with a simple instruction:

- Answer questions about buying and renting homes.
- Keep answers under four sentences.
- Politely decline questions unrelated to property.

This version established the basic role of the assistant. It successfully answered property questions and declined unrelated questions.

**Version 2 – More specific instruction**

I added more details about the topics the assistant could handle, such as property searching, home inspections, rent, leases, and budgeting.

I also instructed it to give simple and practical answers and not invent property prices or availability.

This change made the assistant's role clearer and helped it provide more focused property-related answers.

**Version 3 – Improved instruction**

I further improved the instruction by adding that the assistant should:

- Give simple, practical, and balanced advice.
- Ask for clarification when a question is unclear.
- Avoid making financial decisions on behalf of the user.
- Continue politely declining unrelated questions.

This change helped the assistant handle unclear questions and provide balanced advice.

### What I learned

- How to use `system_instruction` to control the chatbot's behavior.
- How to use `generation_config` to control response generation.
- How to set `max_output_tokens`.
- How to use `thinking_level` with `low` and `high`.
- How to maintain the assistant's persona by sending system instructions with every request.
- How to improve chatbot behavior by changing the system instruction.

### Testing

I tested the assistant with buying, renting, home inspection, rental negotiation, and other property-related questions.

I also tested unrelated questions about Python programming and machine learning. The assistant politely declined them.

I tested an unclear question, "Is this a good deal?", and the assistant asked for more information about the property.

I also compared low and high thinking levels using the same question about whether a family should rent or buy a house. Both settings produced responses when I increased the output token limit.

### Problem I faced

During the high-thinking test, the response was cut off when I used a small output token limit. I increased `max_output_tokens` to 2000, and the response was displayed successfully.

### Result

The property assistant is running successfully. It can answer property-related questions, ask for clarification, and politely decline unrelated questions. I also tested three versions of the system instruction and different generation settings.


