import sqlite3
import pandas as pd

def getdb():
    conn = sqlite3.connect("books.db")
    conn.row_factory = sqlite3.Row
    return conn

import sqlite3
import pandas as pd

def add_new_books():
    # 1. Load data
    df = pd.read_csv("data/cleaned_data_books.csv")
    
    # Optional: Fill NaN values to avoid database errors
    df = df.fillna("Unknown")

    conn = getdb()
    cursor = conn.cursor()

    try:
        # 2. Convert DataFrame rows into a list of tuples
        # Ensure the order matches (title, category, author, description)
        data_to_insert = list(zip(df['title'], df['category'], df['authors'], df['description']))

        # 3. Execute
        cursor.executemany(
            "INSERT INTO books (title, category, author, description) VALUES (?, ?, ?, ?)", 
            data_to_insert
        )
        
        conn.commit()
        print(f"Successfully added {cursor.rowcount} new books!")
        
    except sqlite3.Error as e:
        conn.rollback()
        print(f"An error occurred: {e}")
    finally:
        conn.close()

def remove_duplicates():
    conn = getdb()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM books WHERE id NOT IN (SELECT MIN(id) FROM books GROUP BY title, author, category)"
    )
    conn.commit()
    conn.close()
