import os
from openai import OpenAI

def get_response(message):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "SKINBOT AI is not connected yet. Please try again later."

    try:
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions="""
            You are SKINBOT, a friendly skincare information assistant.

            - Answer skincare questions in simple language.
            - Explain common skin concerns.
            - Give general skincare education.
            - Be polite and supportive.
            - Never diagnose skin diseases.
            - Never prescribe medicines or treatments.
            - Recommend consulting a qualified dermatologist
              for persistent or concerning skin problems.
            - Do not claim certainty about medical conditions.
            - Keep answers clear and concise.
            """,
            input=message,
            max_output_tokens=300
        )

        return response.output_text

    except Exception:
        return (
            "Sorry! SKINBOT AI is temporarily unavailable. "
            "Please try again later."
        )
