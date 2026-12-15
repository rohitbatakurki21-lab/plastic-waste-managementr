```python
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database connection
def get_db():
    conn = sqlite3.connect("plastic_waste.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create database table
def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS collections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            amount REAL NOT NULL,
            waste_type TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Collection page
@app.route('/collection')
def collection():
    return render_template('collection.html')

# Save collected waste
@app.route('/collect', methods=['POST'])
def collect():
    name = request.form['name']
    amount = request.form['amount']
    waste_type = request.form['waste_type']

    conn = get_db()
    conn.execute(
        "INSERT INTO collections (name, amount, waste_type) VALUES (?, ?, ?)",
        (name, amount, waste_type)
    )
    conn.commit()
    conn.close()

    return redirect('/collections')

# Display collection records
@app.route('/collections')
def collections():
    conn = get_db()
    records = conn.execute(
        "SELECT * FROM collections ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template('collections.html', records=records)

if __name__ == '__main__':
    create_table()
    app.run(debug=True)
```
