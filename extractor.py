import os
import json
from dotenv import load_dotenv

from google import genai
from google.genai import types
from pydantic import BaseModel

import openfoodfacts

load_dotenv()

#MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


SYSTEM_PROMPT = """You extract structured product data from photos of a single \
food product. The photos show the SAME product from different sides (front, \
back, sides). Combine information from all of them. Only report what is \
actually visible or clearly implied by the packaging;  \
for fields where the value is unclear, use the provided data from Open Food Facts as a hint ; \
if the hint does not help, and a nullable field is not visible, return null rather than guessing.
"""


# Reads GEMINI_API_KEY from the environment (explicit for clarity).
_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

off_api = openfoodfacts.API(user_agent="Folksextractor/0.1")


async def extract(
    code: str,
    images: list[tuple[bytes, str]],
    schema: type[BaseModel],
) -> BaseModel:
    """images: list of (raw_bytes, mime_type)."""
    parts = [types.Part.from_bytes(data=data, mime_type=mime) for data, mime in images]
    parts.append("Extract the product information from these photos. You might use the following data from Open Food Facts as a hint:")
    try:
        off_response = off_api.product.get(code, fields=['product_quantity', 'product_quantity_unit', 'brands_tags', 'packagings', 'labels_tags'])
    except Exception as e:
        print(f"Error while calling Open Food Facts API: {e}")
        off_response = {}

    print(off_response)
    parts.append(json.dumps(off_response))

    response = await _client.aio.models.generate_content(
        model=MODEL,
        contents=parts,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=schema,
            temperature=0.0,
            thinking_config=types.ThinkingConfig(include_thoughts=True)
        ),
    )
    thoughts = "\n\n".join(
        p.text
        for c in (response.candidates or [])
        for p in (c.content.parts or [])
        if getattr(p, "thought", False) and p.text
    )
    parsed = (
        response.parsed
        if response.parsed is not None
        else schema.model_validate_json(response.text)
    )
    if parsed.flavor in ["Cherry (Tomato variant)", "Double (concentrate)", "Triple (concentrate)"]:
        parsed.flavor = parsed.flavor.split(" ")[0]
    if parsed.variant == "Puree":
        parsed.variant = "Sieved"
    off_matches = []
    if off_response:
        if "product_quantity" in off_response and parsed.quantity == off_response['product_quantity']:
            off_matches.append("product_quantity")
        if "product_quantity_unit" in off_response and parsed.unit == off_response['product_quantity_unit']:
            off_matches.append("product_quantity_unit")
        if "brands_tags" in off_response and parsed.brand in off_response['brands_tags']:
            off_matches.append("brands")
        # packagings is a bit too different to match
        if "labels_tags" in off_response and parsed.is_organic == 'en:organic' in off_response['labels_tags']:
            off_matches.append("is_organic")

    return parsed, thoughts, off_matches
