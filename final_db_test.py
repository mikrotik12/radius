import psycopg2
import urllib.parse
import sys

# Database configuration - using the correct Supabase credentials
DB_HOST = 'db.yzepqnmbdcvnwevnwfke.supabase.co'
DB_NAME = 'postgres'
DB_USER = 'postgres'  # Full username
DB_PASS = 'Mtaani2{54'
DB_PORT = 5432

def test_connection():
    print("Final Supabase Database Connection Test")
    print("=" * 40)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    try:
        # Use properly encoded connection string to handle special characters
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        print()
        
        print("Testing connection...")
        conn = psycopg2.connect(connection_string)
        print("✓ Connection successful!")
        
        cur = conn.cursor()
        
        # Test basic queries
        cur.execute("SELECT version();")
        version = cur.fetchone()
        if version:
            print(f"PostgreSQL version: {version[0]}")
        
        cur.execute("SELECT current_database(), current_user;")
        result = cur.fetchone()
        if result:
            print(f"Connected to database: {result[0]}")
            print(f"Connected as user: {result[1]}")
            
        # Test if we can create tables (to verify permissions)
        try:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS test_connection (
                    id SERIAL PRIMARY KEY,
                    test_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            print("✓ Table creation permission: OK")
            
            cur.execute("DROP TABLE IF EXISTS test_connection;")
            print("✓ Table deletion permission: OK")
        except Exception as e:
            print(f"⚠ Warning: Limited permissions - {e}")
        
        cur.close()
        conn.close()
        
        print("\n🎉 Database connection test completed successfully!")
        return True
        
    except psycopg2.OperationalError as e:
        print(f"✗ Operational error: {e}")
        return False
    except psycopg2.Error as e:
        print(f"✗ Database error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def troubleshooting_guide():
    print("\nTroubleshooting Guide:")
    print("-" * 20)
    print("If connection fails, check:")
    print("1. Supabase project is active")
    print("2. Your IP is whitelisted in Supabase Network Restrictions")
    print("3. Username is exactly: postgres")
    print("4. Password is exactly: Mtaani2{54")
    print("5. Try resetting password in Supabase dashboard")
    print("6. Check Supabase connection pooler status")

if __name__ == "__main__":
    success = test_connection()
    if not success:
        troubleshooting_guide()
        sys.exit(1)