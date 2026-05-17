from flask import Flask, request, render_template, jsonify
from db.db import getdb
import pickle
from model.loader import embedder, generator
from model.generator import generate_response
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

with open("model/books.pkl", "rb") as f:
    books = pickle.load(f)
    
with open("model/book_embiddings.pkl", "rb") as f:
    embeddings = pickle.load(f)
    


# ------------------ PAGES ------------------

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/bot')
def bot():
    return render_template('bot.html')

@app.route('/book')
def book():
    return render_template('book.html')


# ------------------ SERVICES ------------------

def detect_category(message):
    msg = message.lower()

    if any(word in msg for word in ["science", "space", "physics"]):
        return "Science"

    elif any(word in msg for word in ["history", "war", "ancient"]):
        return "History"

    elif any(word in msg for word in ["fiction", "story", "novel"]):
        return "Fiction"

    return None


def get_recommendations(category):
    conn = getdb()

    if category:
        rows = conn.execute(
            "SELECT title, author, category FROM books WHERE category = ? LIMIT 5",
            (category,)
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT title, author, category FROM books LIMIT 5"
        ).fetchall()

    conn.close()

    return [dict(row) for row in rows]


# ------------------ API ------------------

@app.route('/api/books')
def get_books():
    conn = getdb()
    books = conn.execute("SELECT * FROM books LIMIT 40 OFFSET 0").fetchall()
    conn.close()

    return jsonify([dict(b) for b in books])


@app.route('/api/chat', methods=["POST"])
def chat():
    try:
        data = request.get_json()

        user_input = data.get("message", "").strip()
        
        if not user_input:
            return jsonify({"error": "Empty message"}), 400
        
        response = generate_response(
            user_input,
            books,
            embeddings,
            embedder,
            generator
        )
        
        return jsonify({
            "response": response
        })
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": "Something went wrong"}), 500
    
    

# ------------------ RUN ------------------

if __name__ == '__main__':
    app.run(debug=True)