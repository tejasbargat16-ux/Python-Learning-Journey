from flask import Flask, jsonify, request

app = Flask(__name__)


@app.post("/api/echo")
def echo():
    data = request.get_json(silent=True)
    if not data or "text" not in data:
        return jsonify({"error": "JSON body with 'text' required"}), 400
    return jsonify({"received": data["text"], "length": len(data["text"])}), 201


if __name__ == "__main__":
    app.run(debug=True)