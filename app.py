from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory list to hold store data
stores = [
    {
        "name": "My Store",
        "items": [{"name": "Chair", "price": 17.99}, {"name": "Table", "price": 45.50}],
    }
]


# -------------------------------
# 1️⃣ Create a new store
# -------------------------------
@app.post("/store")
def create_store():
    request_data = request.get_json()
    new_store = {"name": request_data["name"], "items": []}
    stores.append(new_store)
    return jsonify(new_store), 201


# -------------------------------
# 2️⃣ Get all stores
# -------------------------------
@app.get("/store")
def get_stores():
    return jsonify({"stores": stores})


# -------------------------------
# 3️⃣ Create an item in a store
# -------------------------------
@app.post("/store/<string:name>/item")
def create_item(name):
    request_data = request.get_json()
    for store in stores:
        if store["name"] == name:
            new_item = {"name": request_data["name"], "price": request_data["price"]}
            store["items"].append(new_item)
            return jsonify(new_item), 201
    return jsonify({"message": "Store not found"}), 404


# -------------------------------
# 4️⃣ Get a specific store
# -------------------------------
@app.get("/store/<string:name>")
def get_store(name):
    for store in stores:
        if store["name"] == name:
            return jsonify(store)
    return jsonify({"message": "Store not found"}), 404


# -------------------------------
# 5️⃣ Get items from a specific store
# -------------------------------
@app.get("/store/<string:name>/item")
def get_store_items(name):
    for store in stores:
        if store["name"] == name:
            # You can return only the list or wrap it in an object
            return jsonify({"items": store["items"]})
    return jsonify({"message": "Store not found"}), 404


# -------------------------------
# Run the app
# -------------------------------
if __name__ == "__main__":
    # app.run(debug=True)
    app.run(host="0.0.0.0", port=5000)
