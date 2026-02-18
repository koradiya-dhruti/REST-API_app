from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage (dictionary)
users = {}

# GET - Get all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# GET - Get single user
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    if user_id in users:
        return jsonify(users[user_id]), 200
    return jsonify({"error": "User not found"}), 404

# POST - Add new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid data"}), 400

    user_id = len(users) + 1
    users[user_id] = {
        "id": user_id,
        "name": data["name"],
        "email": data["email"]
    }

    return jsonify({"message": "User added", "user": users[user_id]}), 201

# PUT - Update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json

    users[user_id]["name"] = data.get("name", users[user_id]["name"])
    users[user_id]["email"] = data.get("email", users[user_id]["email"])

    return jsonify({"message": "User updated", "user": users[user_id]}), 200

# DELETE - Delete user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    deleted_user = users.pop(user_id)
    return jsonify({"message": "User deleted", "user": deleted_user}), 200


if __name__ == '__main__':
    app.run(debug=True)
