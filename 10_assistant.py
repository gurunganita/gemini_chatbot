import json
from config import MODEL, client


# ==========================================
# 1. PROPERTY ASSISTANT INSTRUCTIONS
# ==========================================

SYSTEM_INSTRUCTION = """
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


# ==========================================
# 2. AREA CONVERSION FUNCTION
# ==========================================

def convert_area(value, from_unit, to_unit):

    to_sq_ft = {
        "aana": 342.25,
        "ropani": 342.25 * 16,
        "sq_ft": 1,
        "sq_m": 10.7639104167
    }

    if from_unit not in to_sq_ft or to_unit not in to_sq_ft:
        raise ValueError("Unsupported area unit.")

    area_in_sq_ft = value * to_sq_ft[from_unit]

    result = area_in_sq_ft / to_sq_ft[to_unit]

    return round(result, 2)


# ==========================================
# 3. SAMPLE PROPERTY DATA
# ==========================================

PROPERTIES = [
    {
        "title": "House",
        "location": "Bhaisepati",
        "price_npr": 32000000,
        "bedrooms": 3
    },
    {
        "title": "Apartment",
        "location": "Baneshwor",
        "price_npr": 12500000,
        "bedrooms": 2
    },
    {
        "title": "House",
        "location": "Tokha",
        "price_npr": 25000000,
        "bedrooms": 4
    },
    {
        "title": "Land",
        "location": "Budhanilkantha",
        "price_npr": 15000000,
        "bedrooms": 0
    },
    {
        "title": "House",
        "location": "Kapan",
        "price_npr": 18000000,
        "bedrooms": 3
    },
    {
        "title": "Apartment",
        "location": "Lalitpur",
        "price_npr": 22000000,
        "bedrooms": 2
    },
    {
        "title": "House",
        "location": "Tikathali",
        "price_npr": 21000000,
        "bedrooms": 3
    },
    {
        "title": "Land",
        "location": "Godawari",
        "price_npr": 7000000,
        "bedrooms": 0
    },
    {
        "title": "House",
        "location": "Maitidevi",
        "price_npr": 38000000,
        "bedrooms": 4
    },
    {
        "title": "Apartment",
        "location": "Satdobato",
        "price_npr": 16000000,
        "bedrooms": 1
    }
]


# ==========================================
# 4. PROPERTY SEARCH FUNCTION
# ==========================================

def search_properties(location, max_price):

    matches = [
        property for property in PROPERTIES
        if location.lower() in property["location"].lower()
        and property["price_npr"] <= max_price
    ]

    return matches


# ==========================================
# 5. TOOL DECLARATIONS
# ==========================================

convert_area_tool = {
    "type": "function",
    "name": "convert_area",
    "description": (
        "Convert land area between aana, ropani, "
        "sq_ft, and sq_m."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "value": {
                "type": "number"
            },
            "from_unit": {
                "type": "string",
                "enum": ["aana", "ropani", "sq_ft", "sq_m"]
            },
            "to_unit": {
                "type": "string",
                "enum": ["aana", "ropani", "sq_ft", "sq_m"]
            }
        },
        "required": ["value", "from_unit", "to_unit"]
    }
}


search_properties_tool = {
    "type": "function",
    "name": "search_properties",
    "description": (
        "Find sample properties by location and maximum "
        "price in NPR."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string"
            },
            "max_price": {
                "type": "integer"
            }
        },
        "required": ["location", "max_price"]
    }
}


# ==========================================
# 6. MAP TOOL NAMES TO PYTHON FUNCTIONS
# ==========================================

FUNCTIONS = {
    "convert_area": convert_area,
    "search_properties": search_properties
}

TOOLS = [
    convert_area_tool,
    search_properties_tool
]


# ==========================================
# 7. TOKEN USAGE TRACKING
# ==========================================

session_tokens = 0


def usage_value(usage, key):

    if usage is None:
        return 0

    value = getattr(usage, key, 0)

    return value or 0


def add_usage(*usages):

    global session_tokens

    input_tokens = sum(
        usage_value(usage, "total_input_tokens")
        for usage in usages
    )

    output_tokens = sum(
        usage_value(usage, "total_output_tokens")
        for usage in usages
    )

    total_tokens = sum(
        usage_value(usage, "total_tokens")
        for usage in usages
    )

    session_tokens += total_tokens

    print("\nToken Usage:")
    print("Input tokens:", input_tokens)
    print("Output tokens:", output_tokens)
    print("Turn total tokens:", total_tokens)
    print("Session total tokens:", session_tokens)


# ==========================================
# 8. DETECT WHETHER TOOLS MAY BE REQUIRED
# ==========================================

def needs_tools(user_text):

    text = user_text.lower()

    tool_keywords = [
        "convert",
        "aana",
        "ropani",
        "sq_ft",
        "square feet",
        "square meter",
        "sq_m",
        "find properties",
        "search properties",
        "property in",
        "properties in"
    ]

    return any(keyword in text for keyword in tool_keywords)


# ==========================================
# 9. SEND MESSAGE AND HANDLE RESPONSES
# ==========================================

def send_turn(user_text, previous_id):

    # ======================================
    # PATH 1: NORMAL QUESTIONS WITH STREAMING
    # ======================================

    if not needs_tools(user_text):

        request = {
            "model": MODEL,
            "input": user_text,
            "system_instruction": SYSTEM_INSTRUCTION,
            "generation_config": {
                "max_output_tokens": 2000,
                "thinking_level": "high"
            },
            "stream": True
        }

        if previous_id:
            request["previous_interaction_id"] = previous_id

        stream = client.interactions.create(**request)

        final = None

        print("\nGemini: ", end="", flush=True)

        for event in stream:

            if (
                event.event_type == "step.delta"
                and event.delta.type == "text"
            ):
                print(event.delta.text, end="", flush=True)

            elif event.event_type == "interaction.completed":
                final = event.interaction

        if final is None:
            raise RuntimeError(
                "Gemini did not complete the interaction."
            )

        print()

        add_usage(final.usage)

        return final

    # ======================================
    # PATH 2: REQUESTS THAT MAY NEED TOOLS
    # ======================================

    request = {
        "model": MODEL,
        "input": user_text,
        "system_instruction": SYSTEM_INSTRUCTION,
        "tools": TOOLS,
        "generation_config": {
            "max_output_tokens": 2000,
            "thinking_level": "high"
        }
    }

    if previous_id:
        request["previous_interaction_id"] = previous_id

    first = client.interactions.create(**request)

    function_results = []

    # Check function calls
    for step in first.steps or []:

        if step.type == "function_call":

            print("\nFunction called:", step.name)
            print("Arguments:", step.arguments)

            if step.name not in FUNCTIONS:
                raise ValueError(
                    f"Unknown function: {step.name}"
                )

            result = FUNCTIONS[step.name](**step.arguments)

            print("Function result:", result)

            function_results.append({
                "type": "function_result",
                "name": step.name,
                "call_id": step.id,
                "result": [
                    {
                        "type": "text",
                        "text": json.dumps(result)
                    }
                ]
            })

    # Send function results to Gemini
    if function_results:

        final = client.interactions.create(
            model=MODEL,
            previous_interaction_id=first.id,
            input=function_results,
            system_instruction=SYSTEM_INSTRUCTION,
            tools=TOOLS
        )

        print("\nGemini:", final.output_text)

        add_usage(first.usage, final.usage)

    else:

        final = first

        print("\nGemini:", final.output_text)

        add_usage(final.usage)

    return final


# ==========================================
# 10. MAIN CHAT LOOP
# ==========================================

def main():

    previous_interaction_id = None

    print("\nProperty Assistant")
    print("Ask questions about buying, renting, or properties.")
    print("Commands: /reset, /usage, /quit")

    while True:

        user_text = input("\nYou: ").strip()

        if not user_text:
            continue

        # Quit
        if user_text.lower() == "/quit":

            print("Chat ended. Goodbye!")

            break

        # Reset
        if user_text.lower() == "/reset":

            previous_interaction_id = None

            print("Conversation reset!")

            continue

        # Token usage
        if user_text.lower() == "/usage":

            print("Session total tokens:", session_tokens)

            continue

        try:

            interaction = send_turn(
                user_text,
                previous_interaction_id
            )

            previous_interaction_id = interaction.id

        except Exception as exc:

            print("\nRequest failed:", exc)
            print("You can continue the conversation.")


# ==========================================
# 11. PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()