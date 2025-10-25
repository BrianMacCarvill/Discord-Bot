import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_BOT"))

def gemini_wrapper(contents: str) -> str:
    model = genai.GenerativeModel(
        "gemini-1.5-flash",
        system_instruction="""You are a fact-checking assistant.
        If you are uncertain, say "Unverified" and explain why.
        Add very brief and concise information beyond this format (max 5 lines).
        Make sure the answer is accurate and uses very simple language, without any complex words or phrases."""
    )

    response = model.generate_content(contents)

    return response.text
