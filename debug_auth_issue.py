import psycopg2
import urllib.parse

# Database configuration - debugging the authentication issue
DB_HOST = 'db.yzepqnmbdcvnwevnwfke.supabase.co'
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASS = 'Mtaani2{54'
DB_PORT = 5432

def debug_auth():
    print("Debugging Authentication Issue")
    print("=" * 30)
    
    # Test 1: Connection string approach
    print("Test 1: Connection string approach")
    try:
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        
        conn = psycopg2.connect(connection_string)
        print("✓ Connection successful!")
        cur = conn.cursor()
        cur.execute("SELECT current_user;")
        result = cur.fetchone()
        if result:
            print(f"Authenticated as: {result[0]}")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    print()
    
    # Test 2: Individual parameters approach
    print("Test 2: Individual parameters approach")
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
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
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    print()
    
    # Test 3: Force user parameter
    print("Test 3: Force user parameter")
    try:
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        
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
    except Exception as e:
        print(f"✗ Failed: {e}")

if __name__ == "__main__":
    debug_auth()