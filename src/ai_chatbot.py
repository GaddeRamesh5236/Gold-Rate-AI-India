import os
from dotenv import load_dotenv

load_dotenv()


def answer_question(question: str, market_context: str = "") -> str:
    """Generate answers using Gemini or a local fallback."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return (
            "Gemini API is not configured.\n\n"
            f"{market_context}\n\n"
            "Please configure GEMINI_API_KEY in your .env file."
        )

    try:
        from google import genai

        client = genai.Client(api_key=api_key)

        prompt = f"""
You are Gold Rate AI, an educational assistant for Indian gold-market analysis.

Instructions:
- Explain gold prices, purity, market trends and project calculations.
- Use the supplied market context when relevant.
- Do not invent current gold prices.
- Clearly explain uncertainty.
- Do not provide personalized investment advice.
- Do not claim indicative prices are verified jeweller prices.

Current market context:
{market_context}

User question:
{question}
"""

        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
            contents=prompt
        )

        if response.text:
            return response.text

        return "Gemini returned an empty response. Please try again."

    except Exception as exc:
        print(f"Gemini API error: {exc}")

        return (
            "Unable to connect to Gemini AI.\n\n"
            "Please check your API key, model configuration "
            "and internet connection."
        )
