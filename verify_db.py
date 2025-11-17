import psycopg2

# Your database credentials
DB_HOST = 'db.yzepqnmbdcvnwevnwfke.supabase.co'
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASS = 'Mtaani2{54'
DB_PORT = 5432  # Note: this is an integer, not a string

try:
    print("Attempting to connect to the database...")
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        port=DB_PORT
    )
    print("✓ Connection successful!")
    
    cur = conn.cursor()
    cur.execute("SELECT current_database(), current_user;")
    result = cur.fetchone()
    if result:
        print(f"Connected to database: {result[0]}")
        print(f"Connected as user: {result[1]}")
    else:
        print("Connected but no data returned from query")
    
    cur.close()
    conn.close()
    
except psycopg2.OperationalError as e:
    print(f"✗ Connection failed: {e}")
    print("Please check your database credentials.")
    
except Exception as e:
    print(f"✗ Unexpected error: {e}")