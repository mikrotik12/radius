import os
import psycopg2
from flask import Flask, render_template, request, redirect, url_for, flash
import hashlib
import urllib.parse

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Database configuration - using the EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-us-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.yzepqnmbdcvnwevnwfke'
DB_PASS = 'Mtaani2{54'
DB_PORT = 5432  # Note: this is an integer, not a string

def get_db_connection():
    # Use properly encoded connection string to handle special characters
    encoded_password = urllib.parse.quote_plus(DB_PASS)
    connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    # Connect with SSL (as shown in your dashboard)
    conn = psycopg2.connect(
        connection_string,
        sslmode='require'
    )
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/users')
def users_list():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, username, created_at FROM radius_users ORDER BY created_at DESC;')
    users = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('users.html', users=users)

@app.route('/add_user', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Hash password (in production, use proper hashing like bcrypt)
        hashed_password = hashlib.md5(password.encode()).hexdigest()
        
        conn = get_db_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                'INSERT INTO radius_users (username, password) VALUES (%s, %s);',
                (username, hashed_password)
            )
            conn.commit()
            flash('User added successfully!', 'success')
        except Exception as e:
            conn.rollback()
            flash(f'Error adding user: {str(e)}', 'error')
        finally:
            cur.close()
            conn.close()
        
        return redirect(url_for('users_list'))
    
    return render_template('add_user.html')

@app.route('/clients')
def clients_list():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, name, ip_address, secret, created_at FROM radius_clients ORDER BY created_at DESC;')
    clients = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('clients.html', clients=clients)

@app.route('/add_client', methods=['GET', 'POST'])
def add_client():
    if request.method == 'POST':
        name = request.form['name']
        ip_address = request.form['ip_address']
        secret = request.form['secret']
        
        conn = get_db_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                'INSERT INTO radius_clients (name, ip_address, secret) VALUES (%s, %s, %s);',
                (name, ip_address, secret)
            )
            conn.commit()
            flash('Client added successfully!', 'success')
        except Exception as e:
            conn.rollback()
            flash(f'Error adding client: {str(e)}', 'error')
        finally:
            cur.close()
            conn.close()
        
        return redirect(url_for('clients_list'))
    
    return render_template('add_client.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)