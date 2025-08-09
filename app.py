from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample route
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Hello from Python API server!"})

# POST example
@app.route("/data", methods=["POST"])
def get_data():
    data = request.json
    return jsonify({"you_sent": data}), 201

if __name__ == "__main__":
    app.run(debug=True)
