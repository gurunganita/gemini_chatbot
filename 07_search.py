from config import MODEL, client


# ==========================================
# 1. GET USER QUESTION
# ==========================================

question = input("Ask a question about current information: ")


# ==========================================
# 2. ASK GEMINI WITHOUT GOOGLE SEARCH
# ==========================================

print("\n========== WITHOUT GOOGLE SEARCH ==========")

normal_interaction = client.interactions.create(
    model=MODEL,
    input=question
)

print("\nGemini's answer:")
print(normal_interaction.output_text)


# ==========================================
# 3. ASK THE SAME QUESTION WITH GOOGLE SEARCH
# ==========================================

print("\n========== WITH GOOGLE SEARCH ==========")

try:
    search_interaction = client.interactions.create(
        model=MODEL,
        input=question,
        tools=[{"type": "google_search"}]
    )

    print("\nGemini's grounded answer:")
    print(search_interaction.output_text)

    # Display interaction step types
    print("\n========== INTERACTION STEPS ==========")

    for step in search_interaction.steps:
        print("Step type:", step.type)

        if "search" in step.type.lower():
            print("Search step details:")
            print(step.model_dump())

    # Display sources and citations
    print("\n========== SOURCES ==========")

    found = False

    for step in search_interaction.steps:
        if step.type == "model_output":
            for block in step.content:
                if block.type == "text" and block.annotations:
                    for annotation in block.annotations:
                        if annotation.type == "url_citation":
                            found = True
                            print(
                                f"- {annotation.title}: "
                                f"{annotation.url}"
                            )

    if not found:
        print("No URL citations were returned.")

    # Test a question that does not need search
    print("\n========== SIMPLE QUESTION TEST ==========")

    simple_interaction = client.interactions.create(
        model=MODEL,
        input="What is 25 multiplied by 4?",
        tools=[{"type": "google_search"}]
    )

    print("\nGemini's answer:")
    print(simple_interaction.output_text)

    print("\nInteraction steps:")

    for step in simple_interaction.steps:
        print("Step type:", step.type)

except Exception as error:
    print("\n========== GOOGLE SEARCH UNAVAILABLE ==========")
    print("Error type:", type(error).__name__)
    print("Error details:", error)
    print("\nNormal Gemini responses are working, but Google Search")
    print("could not complete the request with the current API access.")