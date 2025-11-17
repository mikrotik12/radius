import psycopg2
import urllib.parse
import sys

# Database configuration - using the EXACT same approach as your working WinCrush project
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'  # Session pooler host
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'  # Full username for pooler
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_wincrush_approach():
    print("Testing Database Connection Using WinCrush Approach")
    print("=" * 50)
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
        
        print("Testing connection with SSL (same as WinCrush)...")
        conn = psycopg2.connect(
            connection_string,
            sslmode='require'  # Enable SSL connection like in your working example
        )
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
        
        print("\n🎉 WinCrush approach connection test completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

if __name__ == "__main__":
    success = test_wincrush_approach()
    if success:
        print("\n✅ Supabase database connection using WinCrush approach is now working!")
        print("You can now run 'python init_db.py' to initialize the database tables.")
    else:
        print("\n❌ Connection still failing. Please check:")
        print("1. Your password is correct: Emmkash@20")
        print("2. Your Supabase project is active")
        print("3. Your IP is whitelisted in Supabase Network Restrictions")
        print("4. The connection details match your Supabase dashboard")