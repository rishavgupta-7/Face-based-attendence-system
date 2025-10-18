from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime
import subprocess

app = Flask(__name__)


#code to host the file in browser
@app.route('/')
def index():
    return render_template('interface.html', selected_date='', no_data=False)

@app.route('/index.html')
def production():
     return render_template('index.html')




#code to run the attendance_taker script file
@app.route('/attendance_taker', methods=['POST'])
def attendance_taker():
    subprocess.run(["python", "attendance_taker.py"])
    return render_template('interface.html')  # ✅ Redirect to home after execution
    

@app.route('/features_extraction_to_csv', methods=['POST'])
def csv():
    subprocess.run(["python", "features_extraction_to_csv.py"])
    return render_template('interface.html')  # ✅ Redirect to home after execution


@app.route('/get_faces_from_camera_tkinter', methods=['POST'])
def get_face():
    subprocess.run(["python", "get_faces_from_camera_tkinter.py"])
    return render_template('interface.html')  # ✅ Redirect to home after execution



@app.route('/attendance', methods=['POST'])
def attendance():
    selected_date = request.form.get('selected_date')
    selected_date_obj = datetime.strptime(selected_date, '%Y-%m-%d')
    formatted_date = selected_date_obj.strftime('%Y-%m-%d')

    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()

    cursor.execute("SELECT name, time FROM attendance WHERE date = ?", (formatted_date,))
    attendance_data = cursor.fetchall()

    conn.close()

    if not attendance_data:
        return render_template('index.html', selected_date=selected_date, no_data=True)
    
    return render_template('index.html', selected_date=selected_date, attendance_data=attendance_data)

if __name__ == '__main__':
    app.run(debug=True)
