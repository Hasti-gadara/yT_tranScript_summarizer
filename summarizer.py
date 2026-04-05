import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_summary(text):
    """Sends transcript to OpenAI for summarization."""
    if not text or text.startswith("Error"):
        return "No transcript available to summarize."

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo", # or gpt-4
            messages=[
                {"role": "system", "content": "You are a professional assistant that summarizes YouTube videos concisely using bullet points."},
                {"role": "user", "content": f"Please summarize the following transcript:\n\n{text[:12000]}"} # Limit to avoid token overflow
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Summarization failed: {str(e)}"