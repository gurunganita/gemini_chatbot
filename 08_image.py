import base64
from typing import List
from pydantic import BaseModel
from config import MODEL, client


# Define the expected JSON structure
class RoomDescription(BaseModel):
    room_type: str
    main_features: List[str]
    suggested_caption: str


# Read the image in binary mode
with open("room.jpg", "rb") as image_file:
    image_bytes = image_file.read()

# Encode the image into Base64
image_b64 = base64.b64encode(image_bytes).decode("utf-8")

print("Analyzing room image...\n")

# Send image and text to Gemini
interaction = client.interactions.create(
    model=MODEL,
    input=[
        {
            "type": "image",
            "data": image_b64,
            "mime_type": "image/jpeg",
        },
        {
            "type": "text",
            "text": (
                "Analyze this room for a property listing. "
                "Identify the room type, list its main visible features, "
                "and write an attractive caption. "
                "Mention only features visible in the image."
            ),
        },
    ],
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": RoomDescription.model_json_schema(),
    },
)

# Validate Gemini's JSON response using Pydantic
room = RoomDescription.model_validate_json(interaction.output_text)

print("Structured Room Description:")
print(room.model_dump_json(indent=2))