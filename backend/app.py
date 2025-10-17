from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

def get_grade(score):
    try:
        score = float(score)
    except ValueError:
        return "Invalid input"

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

@app.route('/calculate_grade', methods=['POST'])
def calculate_grade():

    data = request.get_json()
    score = data.get('score')

    if score is None:
        return jsonify({"error": "Missing 'score' in request"}), 400

    grade = get_grade(score)

    return jsonify({"score": score, "grade": grade})

if __name__ == '__main__':

    app.run(debug=True, host='0.0.0.0', port=5000)