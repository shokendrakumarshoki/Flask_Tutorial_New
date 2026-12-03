from flask import Flask

app = Flask(__name__)

@app.route('/')
def Home():
    return "Hi Flask"

#use route to create a new page
@app.route('/about')
def About():
    return "Hi Flask, this is the About Page"

#fetch data from the url and return the sum of two numbers
@app.route('/add/<a>/<b>')
def Fetchdata(a, b):
    return f"The sum of {a} and {b} is {int(a) + int(b)}"

if __name__ == '__main__':
    app.run(debug=True)
    