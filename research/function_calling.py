from google.genai import types
from tools.document_search import search_documents
from core.client import client


def send_request_to_gemini(question: str) -> str:

    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=question,
        config=types.GenerateContentConfig(
            tools=[search_documents]
        )
    )

    return response.text
