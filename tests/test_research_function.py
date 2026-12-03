from research.service import generate_research_plan


response = generate_research_plan(
    question='Who caused the collapse of the USSR?'
)

for topic in response.topics:
    print(topic)
