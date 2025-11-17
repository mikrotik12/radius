import psycopg2
import sys

# Database configuration from your Supabase instance
DB_HOST = 'db.yzepqnmbdcvnwevnwfke.supabase.co'
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASS = 'Mtaani2{54'
DB_PORT = '5432'

def test_connection():
    try:
        print("Testing database connection...")
        # Connect to the database
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT
        )
        
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        if version:
            print(f"✓ Connected successfully to PostgreSQL {version[0]}")
        else:
            print("✓ Connected successfully to PostgreSQL (version unknown)")
        
        # Close connection
        cur.close()
        conn.close()
        print("✓ Database connection test passed!")
        return True
        
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False

if __name__ == "__main__":
    test_connection()