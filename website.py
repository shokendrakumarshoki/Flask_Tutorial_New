from flask import Flask, request, render_template
from datetime import datetime
import pymongo
from pymongo import MongoClient

uri = "mongodb+srv://shokendrakumarshoki_db_user:e7SIf50gftpkWs90@programming.tlzpra5.mongodb.net/"
client = pymongo.MongoClient(uri)
db = client.test
collection = db['Flask_Tutorials']

app = Flask(__name__)

@app.route('/')
def website():
    day_of_week = datetime.now().strftime('%A')
    current_time = datetime.now()
    return render_template('index.html', day_of_week=day_of_week, current_time=current_time)

@app.route('/login', methods=['POST'])
def login():
    form_data = request.form.to_dict()
    collection.insert_one(form_data)
    print(form_data)
    return 'Form data submitted successfully!'

if __name__ == '__main__':
    app.run(debug=True)