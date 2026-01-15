from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# ---------- MongoDB connection ----------
import os
from pymongo import MongoClient

mongo_uri = "mongodb://host.docker.internal:27017/"
client = MongoClient(mongo_uri)

db = client["WORLD"]
books = db["BOOKSTORE"]
# ---------- Routes ----------

@app.route("/")
def health():
    return jsonify({"status": "ok", "message": "Bookstore API running with MongoDB"})

# GET /books  -> list all books
@app.route("/books", methods=["GET"])
def list_books():
    result = []
    for doc in books.find():
        doc["_id"] = str(doc["_id"])   # ObjectId -> string for JSON
        result.append(doc)
    return jsonify(result)

# POST /books -> create a new book
@app.route("/books", methods=["POST"])
def create_book():
    data = request.json or {}

    required = ["title", "author", "price"]
    if not all(field in data for field in required):
        return jsonify({"error": "Missing required fields: title, author, price"}), 400

    new_book = {
        "title": data["title"],
        "author": data["author"],
        "price": float(data["price"]),
        "in_stock": bool(data.get("in_stock", True)),
    }

    result = books.insert_one(new_book)
    new_book["_id"] = str(result.inserted_id)
    return jsonify(new_book), 201

# GET /books/<id> -> get one book
@app.route("/books/<id>", methods=["GET"])
def get_book(id):
    try:
        book = books.find_one({"_id": ObjectId(id)})
        if not book:
            return jsonify({"error": "Book not found"}), 404

        book["_id"] = str(book["_id"])
        return jsonify(book), 200

    except Exception:
        return jsonify({"error": "Invalid ID format"}), 400
# PUT /books/<id> -> update a book
@app.route("/books/<id>", methods=["PUT"])
def update_book(id):
    data = request.json or {}

    update_data = {}
    if "title" in data:
        update_data["title"] = data["title"]
    if "author" in data:
        update_data["author"] = data["author"]
    if "price" in data:
        update_data["price"] = float(data["price"])
    if "in_stock" in data:
        update_data["in_stock"] = bool(data["in_stock"])

    if not update_data:
        return jsonify({"error": "No valid fields to update"}), 400

    result = books.update_one(
        {"_id": ObjectId(id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        return jsonify({"error": "Book not found"}), 404

    updated = books.find_one({"_id": ObjectId(id)})
    updated["_id"] = str(updated["_id"])
    return jsonify(updated), 200


@app.route("/books/<id>", methods=["DELETE"])
def delete_book(id):
    result = books.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        return jsonify({"error": "Book not found"}), 404

    return jsonify({"message": "Book deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
