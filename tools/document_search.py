from embeddings.documents import documents, document_embeddings
from embeddings import generate_embedding
from embeddings.similarity import cosine_similarity

MIN_SIMILARITY = 0.5


def search_documents(
        query: str
) -> list[str]:
    """Retrieve the most relevant documents for a query."""

    query_embedding = generate_embedding(query)

    scores = [
        cosine_similarity(query_embedding, embedding)
        for embedding in document_embeddings
    ]



    ranked_documents = sorted(
        zip(documents, scores),
        key=lambda item: item[1],
        reverse=True
    )

    return [document for document, score in ranked_documents[:2] if score >= MIN_SIMILARITY]


