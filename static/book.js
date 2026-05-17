function displayBooks(category) {
    fetch("/api/books")
        .then(response => response.json())
        .then(allBooks => {
            const bookList = document.getElementById("bookList");
            bookList.innerHTML = "";

            const filtered = category === "All" 
                ? allBooks 
                : allBooks.filter(b => b.category === category);

            filtered.forEach(book => {
                const div = document.createElement("div");
                div.className = "book";
                div.innerHTML = `<h3>${book.title}</h3><br>${book.category}<br>${book.author}`;
                bookList.appendChild(div);
            });
        });
}

function filterBooks(category) {
    displayBooks(category);
}

// Load all books initially
displayBooks("All");