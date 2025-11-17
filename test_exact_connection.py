import psycopg2
import urllib.parse

# EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'  # The password you provided earlier
DB_PORT = 5432

def test_exact_connection():
    print("Testing EXACT Connection from Supabase Dashboard")
    print("=" * 50)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    try:
        # Use properly encoded connection string
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        print()
        
        print("Testing connection...")
        conn = psycopg2.connect(
            connection_string,
            sslmode='require'
        )
        print("✓ Connection successful!")
        
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        if version:
            print(f"PostgreSQL version: {version[0]}")
        
        cur.execute("SELECT current_database(), current_user;")
        result = cur.fetchone()
        if result:
            print(f"Connected to database: {result[0]}")
            print(f"Connected as user: {result[1]}")
        
        cur.close()
        conn.close()
        
        print("\n🎉 Exact connection test completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

if __name__ == "__main__":
    success = test_exact_connection()
    if not success:
        print("\n❌ Connection failed. Please check:")
        print("1. Your password is correct")
        print("2. Your IP is whitelisted in Supabase Network Restrictions")
        print("3. The Supabase project is active")