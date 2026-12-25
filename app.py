from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# 1. Connect to database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn


# 2. Create database table
def create_table():
    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            city TEXT NOT NULL,
            gender TEXT
        )
    ''')

    conn.commit()
    conn.close()


# 3. Homepage
@app.route('/')
def home():
    return render_template('index.html')


# 4. Receive form data and save it
@app.route('/submit', methods=['POST'])
def submit():

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    city = request.form['city']
    gender = request.form.get('gender', '')

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO customers (name, email, phone, city, gender)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, email, phone, city, gender))

    conn.commit()
    conn.close()

    return render_template(
        'success.html',
        name=name,
        email=email,
        phone=phone,
        city=city,
        gender=gender
    )


# 5. Admin page: display all customers
@app.route('/admin')
def admin():

    conn = get_db_connection()

    customers = conn.execute(
        'SELECT * FROM customers ORDER BY id DESC'
    ).fetchall()

    conn.close()

    return render_template('admin.html', customers=customers)


# 6. Run application
if __name__ == '__main__':
    create_table()
    app.run(debug=True)
