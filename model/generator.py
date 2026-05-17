from model.recommender import get_top_books

def generate_response(user_input, books, book_embedings, embedder, generator):
    top_books = get_top_books(user_input, books, book_embedings, embedder)
    prompt = build_prompt(user_input, top_books)
    
    result = generator(
        prompt,
        max_new_tokens=200,
        do_sample=True,
        temperature=0.7,
        top_p=0.95,
        repetition_penalty=1.2
    )
    
    response = result[0]["generated_text"]
    
    if "Response:" in response:
        response = response.split("Response:")[-1].strip()
        
    return response


def build_prompt(user_input, top_books):
    book_info = ""
    for book in top_books:
        book_info += f"{book['title']}: {book['description']}: {book['category']}\n"

    prompt = f"""
User is looking for books.

User request:
{user_input}

Available books:
{book_info}

Instructions:
Recommend books in a friendly conversational tone.
Explain WHY each book fits the user.
Keep it short (3-5 sentences).
"""

    return prompt