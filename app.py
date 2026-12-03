from flask import Flask

app = Flask(__name__)

@app.route('/')
def Home():
    return "Hi Flask"

@app.route('/about')
def About():
    return "Hi Flask, this is the About Page"

if __name__ == '__main__':
    app.run(debug=True)
    