from core.client import client
from schemas.research_schemas import ResearchPlan


response = client.models.generate_content(model='gemini-3.5-flash-lite',
                                          contents='What caused the collapse of the Soviet Union?',
                                          config={
                                              'response_mime_type': 'application/json',
                                              'response_json_schema': ResearchPlan.model_json_schema()
                                          }
                                        )


plan = ResearchPlan.model_validate_json(response.text)

print(plan.topics)



print(response.text)