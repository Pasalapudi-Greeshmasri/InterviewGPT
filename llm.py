import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def ask_llm(system, user, temperature=0.2, max_tokens=3000):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to the .env file.")

    response = Groq(api_key=api_key).chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=temperature,
        max_completion_tokens=max_tokens,
        reasoning_effort="low",
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("The model returned an empty reply. Please try again.")
    return content.strip()
