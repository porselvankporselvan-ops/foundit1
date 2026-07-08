from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/report_lost', methods=['POST'])
def report_lost():
    data = request.json
    # DB la save pananum
    return jsonify({"status": "success"})

@app.route('/report_found', methods=['POST'])
def report_found():
    data = request.json
    return jsonify({"status": "success"})

@app.route('/get_matches/<int:item_id>', methods=['GET'])
def get_matches(item_id):
    # matching.py function call pannanum
    return jsonify({"matches": []})

if __name__ == '__main__':
    app.run(debug=True, port=5000)