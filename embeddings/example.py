from embeddings import cosine_similarity, generate_embedding

query = generate_embedding(
    'Why did the USSR collapse?'
)

document_a = generate_embedding('Soviet economic crisis')
document_b = generate_embedding('Python asynchronous programming')

print(cosine_similarity(query, document_a))
print(cosine_similarity(query, document_b))
