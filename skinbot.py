import os
from openai import OpenAI

def get_response(message):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "SKINBOT AI is not connected yet."

    try:
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions="""
            You are SKINBOT, a friendly skincare information assistant.
            Explain general skincare information in simple language.
            Never diagnose skin diseases.
            Never prescribe medicines or treatments.
            Recommend a qualified dermatologist for persistent
            or concerning skin problems.
            """,
            input=message,
            max_output_tokens=300
        )

        return response.output_text

    except Exception as e:
        print("SKINBOT ERROR:", repr(e))
        return "SKINBOT ERROR: " + str(e)
