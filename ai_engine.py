
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


def ask_ai(prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return (
            "Gemini API key not found. "
            "Please check your .env file and restart Streamlit."
        )

    client = genai.Client(api_key=api_key)

    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            return response.text or "AI returned an empty response."

        except Exception as exc:
            message = str(exc).lower()

            temporary_error = any(
                word in message
                for word in [
                    "503",
                    "429",
                    "500",
                    "unavailable",
                    "high demand",
                    "timeout",
                    "timed out",
                    "resource exhausted"
                ]
            )

            if temporary_error and attempt < max_attempts - 1:
                time.sleep(2 * (attempt + 1))
                continue

            if temporary_error:
                return (
                    "Gemini is temporarily busy. "
                    "Please wait a little and try again."
                )

            return f"AI request failed: {exc}"

    return "Unable to get an AI response. Please try again."
