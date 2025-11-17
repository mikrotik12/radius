import psycopg2
import urllib.parse
import sys

# Database configuration with the CORRECT credentials
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_connection():
    print("Testing database connection with detailed diagnostics...")
    print("=" * 60)
    
    # Method 1: Manual connection parameters
    print("Method 1: Manual connection parameters")
    try:
        print(f"  Host: {DB_HOST}")
        print(f"  Database: {DB_NAME}")
        print(f"  User: {DB_USER}")
        print(f"  Port: {DB_PORT}")
        print(f"  Password: {'*' * len(DB_PASS)}")
        
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT,
            sslmode='require'
        )
        print("  ✅ SUCCESS: Connected using manual parameters")
        conn.close()
        return True
    except Exception as e:
        print(f"  ❌ FAILED: {e}")
    
    # Method 2: Properly encoded connection string
    print("\nMethod 2: Properly encoded connection string")
    try:
        # Properly encode the password
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"  Connection string: {connection_string.replace(encoded_password, '*' * len(encoded_password))}")
        
        conn = psycopg2.connect(
            connection_string,
            sslmode='require'
        )
        print("  ✅ SUCCESS: Connected using encoded connection string")
        conn.close()
        return True
    except Exception as e:
        print(f"  ❌ FAILED: {e}")
    
    # Method 3: Raw connection string (unencoded)
    print("\nMethod 3: Raw connection string (unencoded)")
    try:
        # This might fail because of the @ symbol in the password
        raw_connection_string = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"  Raw connection string: {raw_connection_string}")
        
        conn = psycopg2.connect(
            raw_connection_string,
            sslmode='require'
        )
        print("  ✅ SUCCESS: Connected using raw connection string")
        conn.close()
        return True
    except Exception as e:
        print(f"  ❌ FAILED: {e}")
    
    # Method 4: Escaped @ symbol in password
    print("\nMethod 4: Escaped @ symbol in password")
    try:
        escaped_password = DB_PASS.replace('@', '%40')
        escaped_connection_string = f"postgresql://{DB_USER}:{escaped_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"  Escaped connection string: {escaped_connection_string}")
        
        conn = psycopg2.connect(
            escaped_connection_string,
            sslmode='require'
        )
        print("  ✅ SUCCESS: Connected using escaped connection string")
        conn.close()
        return True
    except Exception as e:
        print(f"  ❌ FAILED: {e}")
    
    print("\n" + "=" * 60)
    print("All connection methods failed.")
    print("Recommendations:")
    print("1. Reset your database password in Supabase dashboard")
    print("2. Try a password without special characters")
    print("3. Check if your IP is whitelisted in Supabase Network Restrictions")
    return False

if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)