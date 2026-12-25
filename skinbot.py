import os
from google import genai

def get_response(message):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "SKINBOT is not connected yet."

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message
        )

        return response.text or "Please try asking again."

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        return "Sorry! SKINBOT is temporarily unavailable."
