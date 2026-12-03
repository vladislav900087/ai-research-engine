from pydantic import BaseModel


class ResearchPlan(BaseModel):
    topics: list[str]