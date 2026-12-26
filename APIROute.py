from flask import Flask, request,jsonify
import json
app = Flask(__name__)

@app.route('/api')
def name():
    data = read_data()
    name = request.values.get('name')
    age = request.values.get('age')

    result = {
        'name': name,
        'age': age
    }
    if request.args:
        new_entry = request.args.to_dict()
        data.append(new_entry)
        with open('data.json', 'w') as f:
            json.dump(data, f, indent=2)

    return result

# Read data from file and send as response
@app.route('/read')
def read_data():
    with open('data.json', 'r') as f:
        content = json.load(f)
    # Ensure it returns a list even if data.json currently holds a single dict
    return content if isinstance(content, list) else [content]


if __name__ == '__main__':
    app.run(debug=True)