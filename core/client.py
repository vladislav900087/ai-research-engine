from google import genai
from core.settings import settings



gemini_api_key = settings.gemini_api_key

if gemini_api_key is None:
    raise ValueError('You must provide a gemini_api_key to the application environment (.env.example -> .env)')


client = genai.Client(api_key=gemini_api_key)


