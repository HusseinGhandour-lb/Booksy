import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def get_top_books(
    user_input,
    books,
    books_embeddings,
    embedder,
    top_k=3,
    pool_size=20,
    seen_books=None
):
    # 1. Encode user input
    user_embedding = embedder.encode([user_input])

    # 2. Compute similarity scores
    scores = cosine_similarity(user_embedding, books_embeddings)[0]

    # 3. Get top N candidates (larger pool)
    top_indices = scores.argsort()[-pool_size:][::-1]

    # 4. Filter out already seen books
    if seen_books:
        filtered_indices = [
            i for i in top_indices
            if books[i].get("id", i) not in seen_books
        ]
    else:
        filtered_indices = list(top_indices)

    # 5. Fallback if too few books after filtering
    if len(filtered_indices) < top_k:
        filtered_indices = list(top_indices)

    # 6. Randomly pick from candidates (adds diversity)
    chosen_indices = np.random.choice(
        filtered_indices,
        size=min(top_k, len(filtered_indices)),
        replace=False
    )

    # 7. Return selected books
    top_books = [books[i] for i in chosen_indices]

    return top_books


def compute_book_embeddings(books, embedder):
    book_texts = []

    for book in books:
        text = f"{book['title']}. {book['description']}. Category: {book['category']}"
        book_texts.append(text)

    embeddings = embedder.encode(book_texts)

    return embeddings