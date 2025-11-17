import psycopg2
import urllib.parse

# Database configuration
DB_HOST = "db.yzepqnmbdcvnwevnwfke.supabase.co"
DB_NAME = "postgres"
DB_USER = "postgres"
DB_PASS = "Mtaani2{54"
DB_PORT = 5432

def create_proper_connection_string():
    # Properly URL encode the password
    encoded_password = urllib.parse.quote_plus(DB_PASS)
    connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    print(f"Properly encoded connection string: {connection_string}")
    return connection_string

def test_connection():
    print("Testing database connection with properly encoded credentials...")
    try:
        # Method 1: Using individual parameters (usually more reliable)
        print("Method 1: Individual parameters")
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT
        )
        print("✓ Connection successful with individual parameters!")
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        if version:
            print(f"PostgreSQL version: {version[0]}")
        cur.close()
        conn.close()
        return True
        
    except psycopg2.OperationalError as e:
        print(f"✗ Connection failed with individual parameters: {e}")
        
        # Method 2: Using properly encoded connection string
        try:
            print("\nMethod 2: Properly encoded connection string")
            connection_string = create_proper_connection_string()
            conn = psycopg2.connect(connection_string)
            print("✓ Connection successful with encoded connection string!")
            cur = conn.cursor()
            cur.execute("SELECT version();")
            version = cur.fetchone()
            if version:
                print(f"PostgreSQL version: {version[0]}")
            cur.close()
            conn.close()
            return True
            
        except Exception as e2:
            print(f"✗ Connection failed with encoded connection string: {e2}")
            return False
            
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def check_supabase_settings():
    print("\nSupabase Connection Troubleshooting:")
    print("-" * 40)
    print("1. Verify your password is exactly: Mtaani2{54")
    print("2. Check if your Supabase project is active")
    print("3. Ensure your IP address is allowed in Supabase Network Restrictions")
    print("4. Try resetting your database password in Supabase dashboard")
    print("5. Make sure you're using the correct database user")
    print("\nIn Supabase dashboard:")
    print("- Go to Project Settings > Database")
    print("- Check the Connection String details")
    print("- Verify the user name and password")

if __name__ == "__main__":
    print("Corrected Supabase Database Connection Test")
    print("=" * 50)
    
    success = test_connection()
    
    if not success:
        check_supabase_settings()