from schemas.research_schemas import ResearchPlan
from core.client import client
from research.function_calling import send_request_to_gemini

def generate_research_plan(question: str) -> ResearchPlan:
    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=f'Create a research plan for {question}',
        config={
            'response_mime_type': 'application/json',
            'response_json_schema': ResearchPlan.model_json_schema()
        }

    )

    return ResearchPlan.model_validate_json(response.text)

def research_with_tools(question: str) -> str:
    response = send_request_to_gemini(question)

    return response

