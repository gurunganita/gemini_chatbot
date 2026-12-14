import json
from config import MODEL, client

# 1. AREA CONVERSION FUNCTION

def convert_area(value, from_unit, to_unit):

    # Conversion factors (all units converted to square feet)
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


# 2. SAMPLE PROPERTY DATA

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

# 3. PROPERTY SEARCH FUNCTION

def search_properties(location, max_price):

    matches = [
        property for property in PROPERTIES
        if location.lower() in property["location"].lower()
        and property["price_npr"] <= max_price
    ]

    return matches


# 4. FUNCTION DECLARATIONS FOR GEMINI

convert_area_tool = {
    "type": "function",
    "name": "convert_area",
    "description": (
        "Convert land area between aana, ropani, "
        "sq_ft, and sq_m. Use this function whenever "
        "the user asks for an area unit conversion."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "value": {
                "type": "number",
                "description": "The area value to convert."
            },
            "from_unit": {
                "type": "string",
                "enum": ["aana", "ropani", "sq_ft", "sq_m"],
                "description": "The original area unit."
            },
            "to_unit": {
                "type": "string",
                "enum": ["aana", "ropani", "sq_ft", "sq_m"],
                "description": "The target area unit."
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
        "price in NPR. Use this function when the user "
        "asks to find properties within a specific "
        "location and budget."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The location to search for."
            },
            "max_price": {
                "type": "integer",
                "description": "Maximum property price in NPR."
            }
        },
        "required": ["location", "max_price"]
    }
}


# 5. MAP FUNCTION NAMES TO PYTHON FUNCTIONS
FUNCTIONS = {
    "convert_area": convert_area,
    "search_properties": search_properties
}



# 6. PROVIDE BOTH TOOLS TO GEMINI

tools = [
    convert_area_tool,
    search_properties_tool
]


# 7. GET USER INPUT AND SEND TO GEMINI

print("Property Assistant")
print("Ask about land conversion or sample properties.")
print("Type 'exit' to close the program.\n")

while True:

    prompt = input("You: ")

    if prompt.lower() == "exit":
        print("Goodbye!")
        break

    first = client.interactions.create(
        model=MODEL,
        input=prompt,
        tools=tools
    )


    # 8. EXECUTE FUNCTION CALLS

    function_results = []

    for step in first.steps:

        if step.type == "function_call":

            print("\nFunction called:", step.name)
            print("Arguments:", step.arguments)

            # Execute the requested Python function
            result = FUNCTIONS[step.name](**step.arguments)

            print("Function result:", result)

            # Prepare the result for Gemini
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


    # 9. SEND FUNCTION RESULTS BACK TO GEMINI

    if function_results:

        final = client.interactions.create(
            model=MODEL,
            previous_interaction_id=first.id,
            input=function_results,
            tools=tools
            # tools sdk a function property location find tool
        )

        print("\nGemini:", final.output_text)

    else:

        # If no function is required, print normal response
        print("\nGemini:", first.output_text)

    print()