import psycopg2
import urllib.parse

# EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'  # The password you provided earlier
DB_PORT = 5432

def test_dashboard_format():
    print("Testing Connection with Dashboard Format")
    print("=" * 40)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    # Try the exact format from your dashboard
    print("Using exact format from dashboard:")
    print("postgresql://postgres.uyguukzifczaigitzuol:[YOUR-PASSWORD]@aws-1-eu-west-1.pooler.supabase.com:5432/postgres")
    print()
    
    try:
        # Method 1: Using the exact connection string format
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        
        conn = psycopg2.connect(connection_string)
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
        print(f"✗ Connection failed: {e}")
        
        # Method 2: Try with different password encoding
        try:
            print("\nTrying with different password handling...")
            # Try without URL encoding the password first
            connection_string2 = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
            print(f"Connection string (no encoding): {connection_string2}")
            
            conn = psycopg2.connect(connection_string2)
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
            print(f"✗ Connection failed: {e2}")
            return False

if __name__ == "__main__":
    success = test_dashboard_format()
    if success:
        print("\n🎉 Dashboard format connection worked!")
    else:
        print("\n❌ Dashboard format connection failed.")
        print("\nPlease check:")
        print("1. Reset your database password in Supabase dashboard")
        print("2. Verify your IP is whitelisted")
        print("3. Check if the project is active")