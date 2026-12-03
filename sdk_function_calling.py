from google.genai import types
from tools import search_documents
from client import client


prompt = 'Use search documents to find information about the USSR.'



response = client.models.generate_content(
    model='gemini-3.5-flash-lite',
    contents=prompt,
    config=types.GenerateContentConfig(
        tools=[search_documents],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True
        )
    )
)

history = [
    types.Content(
        role='user',
        parts=[types.Part.from_text(text=prompt)]
    ),
    response.candidates[0].content
]

function_responses = []

if response.function_calls:
    for call in response.function_calls:
        if call.name == 'search_documents':
            result = search_documents(**call.args)
            print(result)

            function_response = types.Part.from_function_response(
                name=call.name,
                response={'result': result}
            )

            function_responses.append(function_response)
            history.append(
                types.Content(
                    role='user',
                    parts=function_responses
                )
            )

final_response = client.models.generate_content(
    model='gemini-3.5-flash-lite',
    contents=history
)

print(final_response.text)
