from flask import Flask, render_template, request
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",  # Update this to your MySQL root password
        database="internship_task_db"
    )

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    success_msg = None
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "INSERT INTO messages (name, email, message) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, email, message))
            conn.commit()
            cursor.close()
            conn.close()
            success_msg = "Data successfully transmitted to the database."
        except Exception as e:
            print(f"Database error: {e}")
            success_msg = "Transmission failed. Check database connection."
            
    return render_template('contact.html', success_msg=success_msg)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)