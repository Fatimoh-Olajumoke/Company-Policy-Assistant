import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(timeout=50000)
)

def generate_answer(question, policy_sections):

    policy_context = "\n\n".join(
        [
            f"Policy: {item['title']}\n{item['content']}"
            for item in policy_sections
        ]
    )

    prompt = f"""
    You are a helpful company policy assistant.

    Answer the employee's question using ONLY the
    company policy information provided below.

    If the information does not contain the answer,
    say that the company policy does not specify it.

    Company policy information:
    {policy_context}

    Employee's question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text