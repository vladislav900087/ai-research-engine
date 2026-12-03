from embeddings import generate_embedding


documents = [
    'The Soviet Union collapsed in 1991.',
    'Perestroika introduced economic and political reforms.',
    'Python supports asynchronous programming.'
]

document_embeddings = [
    generate_embedding(document) for document in documents
]