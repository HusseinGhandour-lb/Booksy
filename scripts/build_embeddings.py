import pickle
from db.booksDB import get_books_from_db
from model.recommender import compute_book_embeddings
from model.loader import embedder

def main():
    print("Fetching books from db")
    books = get_books_from_db()
    
    if not books:
        print("no books found")
        return
    
    print("computing embeddings")
    book_embeddings = compute_book_embeddings(books, embedder)
    
    print("saving embeddings to file")
    with open("model/book_embiddings.pkl", "wb") as f:
        pickle.dump(book_embeddings, f)
        
    with open("model/books.pkl", "wb") as f:
        pickle.dump(books, f)

    print("Done!")
    
if __name__ == "__main__":
    main()