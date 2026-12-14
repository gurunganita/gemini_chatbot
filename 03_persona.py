from config import MODEL, client

previous_interaction_id = None

system_instruction = """
You are a helpful residential property assistant.

Your role is to answer questions about buying and renting homes.
You can help with property searching, home inspections, rent,
leases, budgeting, and basic home-buying decisions.

Give simple, practical, and balanced advice.
Keep every answer under four sentences.
If a question is unclear, ask the user for clarification.
Do not invent property prices, availability, or market information.
Do not make financial decisions on behalf of the user.

If someone asks about an unrelated topic, politely explain
that you can only help with property-related questions.
"""
# prdefined context
#vector database
#make more tools
print("Property Assistant")
print("Type '/reset' to start a new conversation.")
print("Type 'exit' to close the chatbot.\n")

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
        request = {
            "model": MODEL,
            "input": user_input,
            "system_instruction": system_instruction,
            "generation_config": {
                "max_output_tokens": 2000,
                "thinking_level": "high"
            }
        }

        if previous_interaction_id:
            request["previous_interaction_id"] = previous_interaction_id

        interaction = client.interactions.create(**request)

        print("Gemini:", interaction.output_text)

        previous_interaction_id = interaction.id

    except Exception as e:
        print("Something went wrong:", e)