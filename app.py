from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('expenses.db')
    conn.execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, title TEXT, amount REAL, category TEXT, date TEXT)')
    conn.close()

init_db()

@app.route('/expenses', methods=['POST'])
def add():
    d = request.json
    conn = sqlite3.connect('expenses.db')
    conn.execute('INSERT INTO expenses (title, amount, category, date) VALUES (?,?,?,?)', (d['title'], d['amount'], d['category'], d['date']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Expense Added Successfully"})

@app.route('/expenses', methods=['GET'])
def view():
    conn = sqlite3.connect('expenses.db')
    rows = conn.execute('SELECT * FROM expenses').fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(debug=True)