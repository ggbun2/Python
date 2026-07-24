from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Kim"},
    {"id": 2, "name": "Lee"}
]


# GET: 전체 사용자 조회
# http://127.0.0.1/users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

# GET: 특정 사용자 조회
# http://127.0.0.1/users/1
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return jsonify(user)
    return jsonify({"error": "User not found"}), 404

# POST: 사용자 생성
# http://127.0.0.1/users
@app.route("/users", methods=["POST"])
def create_user():
    new_user = request.json
    users.append(new_user)
    return jsonify(new_user), 201

if __name__ == "__main__":
    app.run(debug=True)

