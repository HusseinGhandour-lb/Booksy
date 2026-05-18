# Booksy

Booksy is an end-to-end AI-powered book recommendation system that retrieves books from a database and returns personalized recommendations in natural language.

---

## Features

- Book recommendation engine
- Semantic similarity search using embeddings
- Natural language recommendation responses
- SQLite database integration
- Data preprocessing and cleaning pipeline
- Flask backend integration
- Interactive frontend interface

---

## Technologies Used

- Flask
- SQLite
- Hugging Face Models
- HTML/CSS
- JavaScript
- Pandas
- Scikit-learn

---

## Dataset

The dataset used in this project is located in `data/original_data.csv` and was originally downloaded from Kaggle.

The original dataset contained unnecessary information that could negatively affect model performance. Therefore, data cleaning and preprocessing were performed, including:
- Removing unnecessary columns
- Keeping only relevant book information
- Cleaning missing or duplicated values

The cleaned dataset is stored in:

```txt
data/cleaned_data_books.csv
```

---

## Hugging Face Models

The models are loaded in `model/loader.py`.

### 1. all-MiniLM-L6-v2

A sentence-transformer model used to generate semantic vector embeddings for books and user queries. These embeddings allow similarity comparison between books.

### 2. text2text-generation

A generative NLP pipeline used to transform recommendation outputs into human-readable natural language responses.

---

## System Workflow

1. User enters a book query
2. Query is converted into embeddings
3. Similar books are retrieved from the database
4. AI model generates a natural language recommendation response
5. Suggested books are displayed to the user

---

## Installation

Clone the repository:

```bash
git clone https://github.com/HusseinGhandour-lb/Booksy.git
cd Booksy
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root directory:

```env
HF_TOKEN=your_huggingface_token
```

Run the application:

```bash
python app.py
```

---

## Project Structure

```txt
Booksy/
│
├── app.py
├── books.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── db/
├── model/
├── static/
├── templates/
├── data/
└── screenshots/
```

---

## Current Status

This project is currently under active development.

Planned improvements include:
- Improving recommendation accuracy
- Enhancing frontend UI/UX
- Adding user authentication
- Deploying the application online
- Adding collaborative filtering features

---

## Environment Variables

This project requires a Hugging Face API token.

Create a `.env` file in the root directory and add:

```env
HF_TOKEN=your_huggingface_token
```

You can generate a token from:

https://huggingface.co/settings/tokens

---

## Screenshots

Add screenshots of the application inside the `screenshots/` folder.

Example:

```md
![Homepage]
<img width="1918" height="971" alt="Image" src="https://github.com/user-attachments/assets/df1347b4-37ed-4dcb-83e0-728409e6cfeb" /><br>
<img width="1917" height="573" alt="Image" src="https://github.com/user-attachments/assets/e34216ba-0e37-41ee-8f98-4fc52c8ccbf7" /><br>
![Books]
<img width="1918" height="971" alt="Image" src="https://github.com/user-attachments/assets/7d74c1d7-99b4-43ea-b1cd-55778104a7dc" /><br>
![Recommendations]
<img width="1918" height="971" alt="Image" src="https://github.com/user-attachments/assets/567597d7-b5c8-4ff1-a71d-b34933da0a0f" /><br>
<img width="1918" height="972" alt="Image" src="https://github.com/user-attachments/assets/37c14bb5-c0c1-4c17-b8c2-ab46d1525906" /><br>
```

This project is licensed under the MIT License.
