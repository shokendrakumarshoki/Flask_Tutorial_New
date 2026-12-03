from flask import Flask, request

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

#Fetch data from request JSON
@app.route('/api')
def name():
    name = request.values.get('name')
    age = request.values.get('age')

    age = int(age)
    if age > 18:
        return 'welcome to this site, ' + name + '!'
    else:
        return 'Sorry, you are not allowed to this site'


if __name__ == '__main__':
    app.run(debug=True)
    