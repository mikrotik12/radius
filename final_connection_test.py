import psycopg2
import urllib.parse
import socket

# EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_dns_resolution():
    """Test if we can resolve the hostname"""
    print("DNS Resolution Test:")
    try:
        ip = socket.gethostbyname(DB_HOST)
        print(f"✓ {DB_HOST} resolves to {ip}")
        return True
    except Exception as e:
        print(f"✗ DNS resolution failed: {e}")
        return False

def test_connection_with_debug():
    """Test connection with detailed debugging"""
    print("\nConnection Test with Debugging:")
    print("=" * 30)
    
    # Test DNS first
    if not test_dns_resolution():
        return False
    
    try:
        # Use the simplest approach first
        print(f"Attempting to connect to {DB_HOST}:{DB_PORT}")
        print(f"Database: {DB_NAME}")
        print(f"User: {DB_USER}")
        
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT,
            sslmode='require',
            connect_timeout=10  # Add timeout
        )
        print("✓ Connection successful!")
        
        cur = conn.cursor()
        cur.execute("SELECT version(), current_database(), current_user;")
        result = cur.fetchone()
        if result:
            print(f"PostgreSQL version: {result[0]}")
            print(f"Connected to database: {result[1]}")
            print(f"Authenticated as user: {result[2]}")
        
        cur.close()
        conn.close()
        return True
        
    except psycopg2.OperationalError as e:
        print(f"✗ Operational error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def check_common_issues():
    """Check for common connection issues"""
    print("\nCommon Issue Checklist:")
    print("=" * 20)
    print("1. Password correct: Ensure 'Emmkash@20' is the correct password")
    print("2. IP whitelisted: Check Supabase dashboard Network Restrictions")
    print("3. Project active: Ensure the Supabase project is not paused")
    print("4. User exists: Verify 'postgres.uyguukzifczaigitzuol' is correct")
    print("5. Special characters: '@' in password should be URL encoded")

if __name__ == "__main__":
    print("Final Connection Test for Supabase RADIUS Database")
    print("=" * 50)
    
    success = test_connection_with_debug()
    
    if success:
        print("\n🎉 Connection successful!")
    else:
        print("\n❌ Connection failed.")
        check_common_issues()
        print("\nRecommendation: Reset your database password in Supabase dashboard")