from schemas.document_chunk import DocumentChunk


def chunk_text(
        text: str,
        chunk_size: int = 500,
        overlap: int = 100
) -> list[str]:

    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError('Invalid chunk size or overlap')

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        end = start + chunk_size
        chunks.append(text[start:end])

        if end >= len(text):
            break

    return chunks

print(chunk_text('ABCDEFGHIJ', chunk_size=4, overlap=1))


def create_document_chunks(
        text: str,
        source: str
) -> list[DocumentChunk]:
    return [
        DocumentChunk(
            text=chunk,
            source=source,
            chunk_index=index
        )
        for index, chunk in enumerate(chunk_text(text, chunk_size=4, overlap=1))
    ]

print(create_document_chunks(
    text='ABCDEFGHIJ',
    source='letters.txt'
))


