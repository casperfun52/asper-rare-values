from flask import Flask, jsonify, render_template, g
import sqlite3, os

app = Flask(__name__, template_folder='templates', static_folder='static')
DB_PATH = os.path.join(os.path.dirname(__file__), 'casper.db')

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/rares')
def rares():
    db = get_db()
    rows = db.execute('SELECT * FROM rares').fetchall()
    return jsonify([dict(r) for r in rows])

@app.route('/api/history/<int:rare_id>')
def history(rare_id):
    db = get_db()
    rows = db.execute('SELECT date, price FROM price_history WHERE rare_id=? ORDER BY date DESC', (rare_id,)).fetchall()
    return jsonify([dict(r) for r in rows])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
