import os
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"

def get_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    return genai.Client(api_key=api_key)


def get_response(message):
    try:
        client = get_client()

        if not client:
            return "SKINBOT is not connected yet."

        response = client.models.generate_content(
            model=MODEL,
            contents=message
        )

        return response.text or "Please try asking again."

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        return "Sorry! SKINBOT is temporarily unavailable."


def analyze_image(image_bytes, mime_type):
    try:
        client = get_client()

        if not client:
            return "SKINBOT is not connected yet."

        if mime_type not in ["image/jpeg", "image/png", "image/webp"]:
            return "Please upload a JPG, PNG or WEBP image."

        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type=mime_type
        )

        prompt = """
        You are SKINBOT, an educational skincare information assistant.

        Describe only general visible features of the uploaded image.
        Do not diagnose skin diseases or identify medical conditions.
        Do not prescribe medicines or treatments.
        Explain that an image cannot confirm a skin condition.
        Recommend consulting a qualified healthcare professional
        for personal skin concerns.
        Use simple, friendly language.
        """

        response = client.models.generate_content(
            model=MODEL,
            contents=[prompt, image_part]
        )

        return response.text or "I couldn't analyse this image."

    except Exception as e:
        print("IMAGE ANALYSIS ERROR:", repr(e))
        return "Image analysis is temporarily unavailable."
