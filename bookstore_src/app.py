from flask import Flask, render_template, request, redirect, url_for
import os
import sqlite3

app = Flask(__name__)

DATABASE = "bookstore.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_categories(conn):
    return conn.execute("""
        SELECT *
        FROM category
        ORDER BY categoryName
    """).fetchall()


@app.route("/", methods=["GET"])
def home():
    conn = get_db_connection()
    categories = get_categories(conn)
    conn.close()

    return render_template("index.html", categories=categories)


@app.route("/category", methods=["GET"])
def category():
    category_id = request.args.get("categoryId", type=int)

    conn = get_db_connection()
    categories = get_categories(conn)

    selected_category = conn.execute("""
        SELECT *
        FROM category
        WHERE categoryId = ?
    """, (category_id,)).fetchone()

    books = conn.execute("""
        SELECT *
        FROM book
        WHERE categoryId = ?
        ORDER BY title
    """, (category_id,)).fetchall()

    conn.close()

    if selected_category is None:
        return render_template(
            "error.html",
            categories=categories,
            code=404,
            title="Not Found",
            message="That category doesn't exist."
        ), 404

    return render_template(
        "category.html",
        categories=categories,
        selectedCategory=selected_category,
        books=books,
        heading=selected_category["categoryName"]
    )


@app.route("/search", methods=["POST"])
def search():
    term = request.form.get("search", "").strip()

    conn = get_db_connection()
    categories = get_categories(conn)

    books = conn.execute("""
        SELECT *
        FROM book
        WHERE lower(title) LIKE lower(?)
        ORDER BY title
    """, (f"%{term}%",)).fetchall()

    conn.close()

    return render_template(
        "category.html",
        categories=categories,
        selectedCategory=None,
        books=books,
        heading=f'Search results for "{term}"' if term else "All books"
    )


@app.route("/book", methods=["GET"])
def book_detail():
    book_id = request.args.get("bookId", type=int)

    conn = get_db_connection()
    categories = get_categories(conn)

    book = conn.execute("""
        SELECT book.*, category.categoryName
        FROM book
        JOIN category ON book.categoryId = category.categoryId
        WHERE book.bookId = ?
    """, (book_id,)).fetchone()

    conn.close()

    if book is None:
        return render_template(
            "error.html",
            categories=categories,
            code=404,
            title="Not Found",
            message="We couldn't find that book."
        ), 404

    return render_template(
        "book_detail.html",
        book=book,
        categories=categories
    )


# Additional feature: browse by author
@app.route("/authors", methods=["GET"])
def authors():
    conn = get_db_connection()
    categories = get_categories(conn)

    author_rows = conn.execute("""
        SELECT author, COUNT(*) AS bookCount
        FROM book
        GROUP BY author
        ORDER BY author
    """).fetchall()

    conn.close()

    return render_template("authors.html", categories=categories, authors=author_rows)


@app.route("/author", methods=["GET"])
def author():
    name = request.args.get("name", "").strip()

    conn = get_db_connection()
    categories = get_categories(conn)

    books = conn.execute("""
        SELECT *
        FROM book
        WHERE author = ?
        ORDER BY title
    """, (name,)).fetchall()

    conn.close()

    if not books:
        return render_template(
            "error.html",
            categories=categories,
            code=404,
            title="Not Found",
            message="We don't have any books by that author."
        ), 404

    return render_template(
        "category.html",
        categories=categories,
        selectedCategory=None,
        books=books,
        heading=f"Books by {name}"
    )


@app.route("/add-book", methods=["GET", "POST"])
def add_book():
    conn = get_db_connection()
    categories = get_categories(conn)
    error = None

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        isbn = request.form.get("isbn", "").strip()
        image = request.form.get("image", "").strip()
        price = request.form.get("price", type=float)
        category_id = request.form.get("categoryId", type=int)
        read_now = 1 if request.form.get("readNow") else 0

        if not (title and author and isbn and image) or price is None or category_id is None:
            error = "Please fill in every field."
        elif price < 0:
            error = "Price can't be negative."
        else:
            try:
                cursor = conn.execute("""
                    INSERT INTO book (categoryId, title, author, isbn, price, image, readNow)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (category_id, title, author, isbn, price, image, read_now))
                conn.commit()
                new_id = cursor.lastrowid
                conn.close()
                return redirect(url_for("book_detail", bookId=new_id))
            except sqlite3.IntegrityError as e:
                if "book.isbn" in str(e):
                    error = f"A book with ISBN {isbn} already exists."
                elif "FOREIGN KEY" in str(e):
                    error = "Please pick a valid category."
                else:
                    error = "That book couldn't be saved. Check the fields and try again."

    conn.close()
    return render_template("add_book.html", categories=categories, error=error, form=request.form)


def categories_or_empty():
    try:
        conn = get_db_connection()
        categories = get_categories(conn)
        conn.close()
        return categories
    except sqlite3.Error:
        return []


@app.errorhandler(404)
@app.errorhandler(405)
def handle_http_error(e):
    return render_template(
        "error.html",
        categories=categories_or_empty(),
        code=e.code,
        title=e.name,
        message=e.description
    ), e.code


@app.errorhandler(Exception)
def handle_unexpected_error(e):
    app.logger.exception(e)
    return render_template(
        "error.html",
        categories=categories_or_empty(),
        code=500,
        title="Something went wrong",
        message="An unexpected error occurred. Please try again."
    ), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=True)
