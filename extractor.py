import os
from dotenv import load_dotenv

from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
#MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


SYSTEM_PROMPT = """You extract structured product data from photos of a single \
food product. The photos show the SAME product from different sides (front, \
back, sides). Combine information from all of them. Only report what is \
actually visible or clearly implied by the packaging; if a nullable field is \
not visible, return null rather than guessing."""


# Reads GEMINI_API_KEY from the environment (explicit for clarity).
_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


async def extract(
    images: list[tuple[bytes, str]],
    schema: type[BaseModel],
) -> BaseModel:
    """images: list of (raw_bytes, mime_type)."""
    parts = [types.Part.from_bytes(data=data, mime_type=mime) for data, mime in images]
    parts.append("Extract the product information from these photos.")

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
    return parsed, thoughts
