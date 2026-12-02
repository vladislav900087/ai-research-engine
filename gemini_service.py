from schemas import ResearchPlan
from client import client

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

