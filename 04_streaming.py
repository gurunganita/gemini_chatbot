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

print("Property Assistant - Streaming Chatbot")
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
        print("Conversation reset!\n")
        continue

    try:
        request = {
            "model": MODEL,
            "input": user_input,
            "system_instruction": system_instruction,
            "generation_config": {
                "max_output_tokens": 2000,
                "thinking_level": "high"
                #respose quick unfivector database fetch to responseltered on 
                #rag
                # tool not limited a function, 
                
            },
            "stream": True
        }

        if previous_interaction_id:
            request["previous_interaction_id"] = previous_interaction_id

        stream = client.interactions.create(**request)

        print("Gemini: ", end="", flush=True)

        for event in stream:

            if event.event_type == "step.delta" and event.delta.type == "text":
                print(event.delta.text, end="", flush=True)

            elif event.event_type == "interaction.completed":
                previous_interaction_id = event.interaction.id

                print("\n")
                print("Interaction ID:", event.interaction.id)
                print("Token Usage:", event.interaction.usage)
                print()

    except Exception as e:
        print("\nSomething went wrong:", e, "\n")