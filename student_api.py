from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"name": "Vinay", "score": 85},
    {"name": "Rahul", "score": 90},
    {"name": "Asha", "score": 78},
    {"name": "Priya", "score": 92},
    {"name": "Arjun", "score": 75}
]

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

if __name__ == "__main__":
    app.run(debug=True)