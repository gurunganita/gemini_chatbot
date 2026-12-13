from pydantic import BaseModel, ValidationError
from typing import Literal
from config import MODEL, client


# Define the structure of a property
class Property(BaseModel):
    title: str
    location: str
    bedrooms: int
    price_npr: int | None = None
    land_area_aana: float
    property_type: Literal["house", "apartment", "land"]


# Five different property listings
listings = [
    """
    3 BHK house for sale in Bhaisepati, Lalitpur.
    4 aana land. Price: 3 crore 20 lakh.
    """,

    """
    A beautiful two-bedroom apartment is available for sale
    in Baneshwor, Kathmandu. Land area: 2 aana.
    Asking price is NPR 1 crore 25 lakh.
    """,

    """
    For sale: A residential house located in Tokha, Kathmandu.
    It has 4 bedrooms and sits on 6 aana of land.
    Price: Rs. 2,50,00,000.
    """,

    """
    Residential land for sale in Budhanilkantha, Kathmandu.
    The plot measures 5 aana.
    Asking price: NPR 1 crore 50 lakh.
    Bedrooms: 0.
    """,

    """
    A spacious four-bedroom house located in Kapan, Kathmandu.
    The property has 5 aana of land and is available for sale.
    Contact the owner for price details.
    """
]


# Process each listing
for index, listing in enumerate(listings, start=1):

    print(f"\n--- Property Listing {index} ---")

    prompt = f"""
    Extract the property details from this listing:

    {listing}

    Follow these rules:
    - Extract the price in NPR as an integer.
    - Convert crore and lakh into the correct NPR amount.
    - If the price is not mentioned, set price_npr to null.
    - Never estimate or invent a missing price.
    - Property type must be house, apartment, or land.
    - Extract the land area in aana.
    - If the property is land, use 0 for bedrooms.
    """

    try:
        interaction = client.interactions.create(
            model=MODEL,
            input=prompt,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": Property.model_json_schema(),
            },
        )

        property_data = Property.model_validate_json(
            interaction.output_text
        )

        print("Extracted Property Details:")
        print(property_data)

    except ValidationError as e:
        print("Could not validate Gemini's response.")
        print("Raw response:", interaction.output_text)
        print("Validation details:", e)