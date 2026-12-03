from embeddings import generate_embedding
from research.service import research_with_tools


response = research_with_tools(question='Use search_documents to find information about the USSR.')

print(response)

