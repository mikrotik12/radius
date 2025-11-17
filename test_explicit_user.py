import psycopg2
import urllib.parse

# EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'  # The password you provided earlier
DB_PORT = 5432

def test_explicit_user():
    print("Testing Connection with Explicit User Parameter")
    print("=" * 45)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    try:
        # Method 1: Individual parameters with explicit user
        print("Method 1: Individual parameters with explicit user")
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT,
            sslmode='require'
        )
        print("✓ Connection successful!")
        
        cur = conn.cursor()
        cur.execute("SELECT current_database(), current_user;")
        result = cur.fetchone()
        if result:
            print(f"Connected to database: {result[0]}")
            print(f"Connected as user: {result[1]}")
        
        cur.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"✗ Method 1 failed: {e}")
        
        # Method 2: Connection string with explicit user parameter
        try:
            print("\nMethod 2: Connection string with explicit user parameter")
            encoded_password = urllib.parse.quote_plus(DB_PASS)
            connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
            
            conn = psycopg2.connect(
                connection_string,
                user=DB_USER,  # Explicitly set user
                sslmode='require'
            )
            print("✓ Connection successful!")
            
            cur = conn.cursor()
            cur.execute("SELECT current_database(), current_user;")
            result = cur.fetchone()
            if result:
                print(f"Connected to database: {result[0]}")
                print(f"Connected as user: {result[1]}")
            
            cur.close()
            conn.close()
            return True
            
        except Exception as e2:
            print(f"✗ Method 2 failed: {e2}")
            return False

if __name__ == "__main__":
    success = test_explicit_user()
    if success:
        print("\n🎉 Connection with explicit user worked!")
    else:
        print("\n❌ All methods failed. The issue might be:")
        print("1. Incorrect password")
        print("2. IP not whitelisted")
        print("3. Project configuration issue")