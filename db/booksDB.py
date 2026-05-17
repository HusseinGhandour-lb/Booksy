from db import getdb

def get_books_from_db():
    # Ensure the connection is closed after use
    with getdb() as conn:
        try:
            # Execute and fetch data
            query = "SELECT title, category, description FROM books"
            rows = conn.execute(query).fetchall()
            
            # Map to dictionaries
            return [
                {
                    "title": row["title"], 
                    "category": row["category"], 
                    "description": row["description"]
                } 
                for row in rows
            ]
        except Exception as e:
            print(f"Database error: {e}")
            return []
        
if __name__ == "__main__":
    print('you are using bookDB.py file')