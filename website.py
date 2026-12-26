from flask import Flask, request, render_template, redirect, render_template_string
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
    error = None
    if request.method == "POST":
        try:
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "").strip()
            if not email:
                raise ValueError("Email is required")
            if not password:
                raise ValueError("Password is required")

            collection.insert_one({"email": email, "password": password})
            return redirect("/success")  # 3. Redirect on success
            
        except Exception as e:
            error = str(e)  # 4. Stay on same page and store error
            
    return render_template_string('<h3 class="h3 mb-3 fw-normal">Error</h3><p class="text-danger">{{ error }}</p>', error=error)

@app.route("/success")
def success():
    return "<h1>Data submitted successfully</h1>"

if __name__ == '__main__':
    app.run(debug=True)