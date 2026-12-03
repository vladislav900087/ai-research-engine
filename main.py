from sdk_function_calling import send_request_to_gemini
from gemini_service import research_with_tools


response = research_with_tools(question='Use search_documents to find information about the USSR.')

print(response)