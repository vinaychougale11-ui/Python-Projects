import requests
import sqlite3


con = sqlite3.connect("books.db")
cur = con.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER
)
""")


url = "https://openlibrary.org/search.json?q=python&limit=10"

try:
    
    response = requests.get(
        url,
        headers={"User-Agent": "BookAssignment/1.0 (student@example.com)"},
        timeout=20
    )

    
    print("Status Code:", response.status_code)

    response.raise_for_status()

    
    data = response.json()

    
    for book in data.get("docs", []):
        title = book.get("title", "Unknown")
        author = ", ".join(book.get("author_name", ["Unknown"]))
        year = book.get("first_publish_year")

        cur.execute("""
        INSERT INTO books (title, author, year)
        VALUES (?, ?, ?)
        """, (title, author, year))

    con.commit()

    
    cur.execute("SELECT * FROM books")

    print("\nBOOK DETAILS")
    for row in cur.fetchall():
        print(row)

except requests.exceptions.RequestException as e:
    print("API Error:", e)

except ValueError as e:
    print("Invalid JSON response:", e)
    print("Response received:", response.text[:500])

finally:
    con.close()