import os
from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

# Retrieve the database connection URL from environment variables set in docker-compose
DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    """Establish and return a connection to the PostgreSQL database."""
    conn = psycopg2.connect(DATABASE_URL)
    return conn

def init_db():
    """Initialize the database by creating a simple test table if it doesn't exist."""
    conn = get_db_connection()
    cur = conn.cursor()
    # Create a table to track visitor timestamps
    cur.execute('''
        CREATE TABLE IF NOT EXISTS visits (
            id SERIAL PRIMARY KEY,
            visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    ''')
    conn.commit()
    cur.close()
    conn.close()

@app.route('/')
def home():
    """Handle incoming web requests, log a visit to the database, and return a status message."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        # Insert a new visit record into the database
        cur.execute('INSERT INTO visits DEFAULT VALUES;')
        conn.commit()
        
        # Count the total number of visits recorded in the database
        cur.execute('SELECT COUNT(*) FROM visits;')
        count = cur.fetchone()[0]
        
        cur.close()
        conn.close()
        
        return jsonify({
            "status": "success",
            "message": "Connected to PostgreSQL successfully!",
            "total_visits": count
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    # Initialize the database table upon application startup
    init_db()
    # Run the Flask development server, listening on all available IP addresses
    app.run(host='0.0.0.0', port=5000)