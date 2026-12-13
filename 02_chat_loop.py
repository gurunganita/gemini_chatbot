from config import MODEL, client

previous_interaction_id = None

print("Gemini Chatbot")
print("Type '/reset' to start a new conversation.")
print("Type 'exit' to end the conversation.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Chat ended. Goodbye!")
        break

    if not user_input:
        print("Please enter a message.")
        continue

    if user_input.lower() == "/reset":
        previous_interaction_id = None
        print("Conversation reset!")
        continue

    try:
        if previous_interaction_id is None:
            interaction = client.interactions.create(
                model=MODEL,
                input=user_input
            )
        else:
            interaction = client.interactions.create(
                model=MODEL,
                input=user_input,
                previous_interaction_id=previous_interaction_id
            )

        print("Gemini:", interaction.output_text)

        previous_interaction_id = interaction.id

    except Exception as e:
        print("Something went wrong:", e)