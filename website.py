from flask import Flask, request, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def website():
    day_of_week = datetime.now().strftime('%A')
    current_time = datetime.now()
    return render_template('index.html', day_of_week=day_of_week, current_time=current_time)

@app.route('/login', methods=['POST'])
def login():
    form_data = request.form.to_dict()
    print(form_data)
    return form_data

if __name__ == '__main__':
    app.run(debug=True)