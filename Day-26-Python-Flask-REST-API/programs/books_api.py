from flask import Flask, jsonify, request, abort

app = Flask(__name__)

books = [
    {"id": 1, "title": "Python Crash Course", "author": "Eric Matthes"},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin"},
]
next_id = 3


def find_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)


@app.get("/api/books")
def list_books():
    return jsonify(books)


@app.get("/api/books/<int:book_id>")
def get_book(book_id):
    book = find_book(book_id)
    if book is None:
        abort(404)
    return jsonify(book)


@app.post("/api/books")
def create_book():
    global next_id
    data = request.get_json(silent=True) or {}
    if not data.get("title") or not data.get("author"):
        return jsonify({"error": "title and author are required"}), 400

    book = {"id": next_id, "title": data["title"], "author": data["author"]}
    next_id += 1
    books.append(book)
    return jsonify(book), 201


@app.put("/api/books/<int:book_id>")
def update_book(book_id):
    book = find_book(book_id)
    if book is None:
        abort(404)
    data = request.get_json(silent=True) or {}
    book["title"] = data.get("title", book["title"])
    book["author"] = data.get("author", book["author"])
    return jsonify(book)


@app.delete("/api/books/<int:book_id>")
def delete_book(book_id):
    book = find_book(book_id)
    if book is None:
        abort(404)
    books.remove(book)
    return "", 204


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "Method not allowed"}), 405


if __name__ == "__main__":
    app.run(debug=True)