import sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from pipeline.cleaner import load_and_clean_data
from pipeline.analyzer import compute_statistics
from pipeline.visualizer import generate_visualizations

app = Flask(__name__)
app.secret_key = 'tupm_26_1251_delacruz_secret_key'
DB_PATH = 'database.db'
DATA_PATH = 'data/raw/AirQualityUCI.csv'

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        ''')

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please sign in to access the ENV-01 Research Dashboard.', 'warning')
            return redirect(url_for('signin'))
        return f(*args, **kwargs)
    return decorated

@app.route('/')
def index():
    return redirect(url_for('dashboard' if 'user_id' in session else 'signin'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        if len(username) < 3 or len(password) < 6:
            flash('Username must be 3+ chars and password 6+ chars.', 'danger')
            return redirect(url_for('signup'))
        try:
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(
                    'INSERT INTO users (username, password_hash) VALUES (?, ?)',
                    (username, generate_password_hash(password))
                )
            flash('Account created! Please sign in.', 'success')
            return redirect(url_for('signin'))
        except sqlite3.IntegrityError:
            flash('Username already exists.', 'danger')
    return render_template('signup.html')

@app.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        with sqlite3.connect(DB_PATH) as conn:
            user = conn.execute(
                'SELECT id, password_hash FROM users WHERE username = ?', (username,)
            ).fetchone()
        if user and check_password_hash(user[1], password):
            session['user_id'] = user[0]
            session['username'] = username
            return redirect(url_for('dashboard'))
        flash('Invalid username or password.', 'danger')
    return render_template('signin.html')

@app.route('/signout')
def signout():
    user = session.pop('username', 'Researcher')
    session.clear()
    return render_template('signout.html', username=user)

@app.route('/dashboard')
@login_required
def dashboard():
    df = load_and_clean_data(DATA_PATH)
    stats = compute_statistics(df)
    generate_visualizations(df)
    return render_template('dashboard.html', stats=stats, username=session['username'])

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
