import psycopg2
import urllib.parse

# Database configuration
DB_HOST = 'db.yzepqnmbdcvnwevnwfke.supabase.co'
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASS = 'Mtaani2{54'
DB_PORT = 5432

def debug_connection():
    print("Debugging Database Connection")
    print("=" * 30)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    # Method 1: Connection string with explicit parameters
    print("Method 1: Connection string with explicit user parameter")
    try:
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        
        # Add explicit user parameter to override any defaults
        conn = psycopg2.connect(
            connection_string,
            user=DB_USER  # Explicitly set user
        )
        print("✓ Connection successful!")
        cur = conn.cursor()
        cur.execute("SELECT current_user;")
        result = cur.fetchone()
        if result:
            print(f"Authenticated as: {result[0]}")
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    print()
    
    # Method 2: Individual parameters with explicit user
    print("Method 2: Individual parameters with explicit user")
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,  # Explicitly set user
            password=DB_PASS,
            port=DB_PORT
        )
        print("✓ Connection successful!")
        cur = conn.cursor()
        cur.execute("SELECT current_user;")
        result = cur.fetchone()
        if result:
            print(f"Authenticated as: {result[0]}")
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    print()
    
    # Method 3: Check if there's a .pgpass file or environment variables
    print("Method 3: Checking for potential credential conflicts")
    import os
    pgpass = os.environ.get('PGPASSFILE', '~/.pgpass')
    pguser = os.environ.get('PGUSER')
    pgpassword = os.environ.get('PGPASSWORD')
    
    if pguser:
        print(f"Environment variable PGUSER: {pguser}")
    if pgpassword:
        print(f"Environment variable PGPASSWORD: {'*' * len(pgpassword) if pgpassword else 'Not set'}")
    print(f"PGPASS file location: {pgpass}")
    
    return False

if __name__ == "__main__":
    debug_connection()