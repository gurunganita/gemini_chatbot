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


## Level 4: Streaming Responses

File: `04_streaming.py`

### What I did

In this level, I implemented streaming responses using the Gemini Interactions API. Instead of waiting for the complete response, the chatbot displays text as it is generated.

I also combined streaming with the Level 3 property assistant. The chatbot maintains conversation memory using `previous_interaction_id` and displays the interaction ID and token usage after every response.

### What I learned

- How to enable streaming using `stream=True`.
- How to process streaming events using a for loop.
- How to identify text using `step.delta` events.
- How to display text immediately using `flush=True`.
- How to get the interaction ID and token usage from `interaction.completed`.
- How to combine streaming with conversation memory.
- How to reset and exit a streaming chatbot.

### Events observed

During testing, I received events such as `interaction.created`, `interaction.status_update`, `step.start`, `step.delta`, `step.stop`, and `interaction.completed`.

### Problem I faced

While checking the event types, the event labels appeared together with the generated text in the terminal. I removed the temporary event-printing statement from the final code so that the response displays more clearly.

### Result

The streaming chatbot is running successfully. I tested progressive responses, conversation memory, the reset command, and token usage. The chatbot also displays the interaction ID after each completed response.


## Level 5: Structured Output

File: `05_structured.py`

### What I did

In this level, I used Pydantic to define a structure for property information. I connected this structure with Gemini's structured output feature to extract property details in JSON format.

I created a Property model containing title, location, bedrooms, price, land area, and property type.

I also tested five different property listings written in different styles. I made the price field optional so that if a listing does not mention its price, the program returns None instead of inventing a value.

I added validation error handling using Pydantic's ValidationError.

### What I learned

- How to create a data model using Pydantic.
- How to use BaseModel to define the structure of data.
- How to use Literal to restrict property types.
- How to generate a JSON schema using model_json_schema().
- How to use response_format for structured output.
- How to validate JSON responses using model_validate_json().
- How to make a field optional using None.
- How to handle validation errors.

### Problem I faced

Initially, I got a NameError because I forgot to import the client from config.py. I fixed it by importing MODEL and client from config.py.

I also learned that some property listings may not contain all the information, so I made the price field optional.

### Result

The program is running successfully. I tested five different property listings and received valid Property objects for all of them.

I also verified that 3 crore 20 lakh was converted into NPR 32,000,000 and that a listing without a price returned None.


## Level 6: Function Calling

### Objective
Learn how Gemini can call Python functions to perform specific tasks and use their results to generate answers.

### What I implemented
- Created a `convert_area()` function to convert between aana, ropani, square feet, and square meters.
- Created a `search_properties()` function to search sample properties by location and maximum price.
- Declared both functions as tools using function declarations.
- Connected the declared functions to their actual Python implementations.
- Detected function calls from Gemini's interaction steps.
- Executed the requested Python functions and sent their results back to Gemini.
- Handled multiple function calls in a single request.

### What I learned
- What function calling is and how it works.
- How to declare tools for Gemini.
- How to execute Python functions based on Gemini's arguments.
- How to send function results back to Gemini.
- How Gemini uses function results to generate its final response.

### Testing

1. Converted 2 ropani into 10,952 square feet.
2. Converted 3 aana into 1,026.75 square feet.
3. Converted both measurements in one request and calculated the total as 11,978.75 square feet.
4. Searched for properties in Bhaisepati below NPR 35,000,000 and received a matching property priced at NPR 32,000,000.
5. Tested a normal greeting and confirmed that no function call was required.

### Result
Successfully implemented function calling with two Python functions. Gemini can request functions, receive their results, and use those results to answer property-related questions.


## Level 7: Google Search Grounding

**File:** `07_search.py`

### What I learned
- How to send a request to Gemini with the built-in Google Search tool.
- The difference between a normal Gemini response and a search-grounded response.
- How to inspect interaction steps and extract URL citations.
- How to handle API errors using Python exception handling.

### What I implemented
- Asked the same question twice: first without Google Search and then with Google Search.
- Displayed the normal Gemini response.
- Attempted to retrieve a grounded response and its sources.
- Added error handling to display API errors without crashing the program.
- Included a simple arithmetic test to check whether Google Search is needed.

### Problem faced
The normal Gemini request worked, but the Google Search request failed because of an API quota limitation.

The exact error returned was:

`RateLimitError: Error code: 429`

`You exceeded your current quota, please check your plan and billing details.`

The Google AI Studio dashboard showed that the project was on the Free Tier and had recorded both HTTP 429 (TooManyRequests) and HTTP 503 (ServiceUnavailable) errors.

### Result
The normal Gemini request successfully answered the question "Who is the founder of Python?" with Guido van Rossum as the answer.

The Google Search request could not complete because of the quota error, so no grounded answer or source citations were returned. The arithmetic test could not run because the search request failed first.

The error was handled successfully using a try-except block. The Google Search implementation is preserved for testing again when API access is available.


## Level 8: Image Understanding

In this level, I learned how to send an image to Gemini along with a text instruction and get a response based on the image.

I used a room photograph (`room.jpg`) and converted it into Base64 format before sending it to Gemini.

**What I implemented:**
- Read an image file in binary mode.
- Converted image data into Base64 using Python.
- Sent image and text input together to Gemini.
- Generated a property-listing description of the room.
- Used Pydantic to define and validate the structured JSON response.

**Structured output fields:**
- `room_type`: Type of room.
- `main_features`: List of visible features.
- `suggested_caption`: Property listing caption.

**Testing:** Successfully tested the image description and structured JSON response using `08_image.py`.

**Files:** `08_image.py`, `room.jpg`

**What I learned:** Gemini can understand images along with text instructions. This is an example of multimodal AI.


## Level 9: Conversation History and Token Usage

In this level, I created `09_history.py` to manage conversation history using Python and Gemini.

### Features
- Maintains conversation history in Python.
- Uses `store=False` to send the complete conversation history with each request.
- Saves conversations as JSON files inside the `chats/` folder.
- Resumes previous conversations using the `--resume` argument.
- Tracks input, output, and total tokens for every interaction.
- Supports `/reset` to clear conversation history.

### Ten-Turn Input Token Experiment

I tested the chatbot with ten different questions and recorded the input token usage.

| Turn | Input Tokens |
|---|---:|
| 1 | 2 |
| 2 | 17 |
| 3 | 342 |
| 4 | 765 |
| 5 | 1,164 |
| 6 | 1,624 |
| 7 | 2,107 |
| 8 | 2,561 |
| 9 | 3,062 |
| 10 | 3,650 |

### Observation

The input token count increases with each turn because the complete conversation history is sent to Gemini with every request. Longer conversations require more input tokens.

### Testing

- Tested conversation memory across multiple turns.
- Verified that conversation history was saved in JSON format.
- Tested resuming a previously saved conversation.
- Verified input, output, and total token usage.


## Level 10: Complete Property Assistant

For the final level, I combined the features from the previous levels into one terminal-based property assistant.

### Features

- Remembers previous messages using `previous_interaction_id`.
- Uses a residential property assistant persona.
- Streams normal responses from Gemini.
- Converts land area between aana, ropani, square feet, and square meters.
- Searches sample properties based on location and maximum price.
- Tracks input, output, and total token usage.
- Supports `/reset`, `/usage`, and `/quit` commands.
- Handles errors without immediately closing the chatbot.

### Tools

**1. convert_area**

Converts land area between different units.

**2. search_properties**

Searches sample property data using location and maximum price in NPR.

### Conversation Handling

I used stateful conversation history with `previous_interaction_id`. This allows Gemini to remember previous messages without manually sending the entire conversation history with every request.

Normal questions use streaming responses. Requests that may require Python functions are routed to a non-streaming request with function calling. This approach avoids the streaming and function-calling issue encountered during implementation.

### Testing

I tested the assistant with a ten-turn conversation.

| Test | Result |
|---|---|
| Normal property questions | Passed |
| Rental agreement advice | Passed |
| Convert 2 ropani to square meters | Passed |
| Convert 5 aana to square feet | Passed |
| Search properties in Kapan | Passed |
| Follow-up about Kapan property | Passed |
| Search properties in Bhaisepati | Passed |
| Follow-up about Bhaisepati property | Passed |
| Handle unrelated questions | Passed |
| Maintain property assistant persona | Passed |
| `/usage` command | Passed |
| `/reset` command | Passed |
| `/quit` command | Passed |

The ten-turn test used 

