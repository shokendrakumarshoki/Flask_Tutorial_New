from flask import Flask, request,jsonify
import json
app = Flask(__name__)

@app.route('/api')
def name():
    name = request.values.get('name')
    age = request.values.get('age')

    result = {
        'name': name,
        'age': age
    }
    with open('data.json', 'w') as f:
        json.dump(result, f)

    return result

# Read data from file and send as response
@app.route('/read')
def read_data():
    with open('data.json', 'r') as f:
        data = json.load(f)

    return data

if __name__ == '__main__':
    app.run(debug=True)