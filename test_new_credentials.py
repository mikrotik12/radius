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
    try:
        # Use properly encoded connection string to handle special characters
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        
        print(f"Attempting to connect with:")
        print(f"  Host: {DB_HOST}")
        print(f"  Database: {DB_NAME}")
        print(f"  User: {DB_USER}")
        print(f"  Port: {DB_PORT}")
        
        # Connect to the database with SSL (as shown in your dashboard)
        conn = psycopg2.connect(
            connection_string,
            sslmode='require'
        )
        cur = conn.cursor()
        
        # Test query to verify connection
        cur.execute("SELECT version();")
        version = cur.fetchone()
        print(f"\n✅ Successfully connected to database!")
        if version:
            print(f"Database version: {version[0]}")
        else:
            print("Could not retrieve database version")
        
        # Check if our tables exist
        cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';")
        tables = cur.fetchall()
        print(f"\nAvailable tables:")
        for table in tables:
            print(f"  - {table[0]}")
        
        # Close connection
        cur.close()
        conn.close()
        
        print(f"\n✅ Database connection test PASSED!")
        return True
        
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print("\nPlease check:")
        print("1. Your password is correct")
        print("2. Your IP is whitelisted in Supabase Network Restrictions")
        print("3. Consider resetting your database password in Supabase dashboard")
        return False

if __name__ == "__main__":
    print("Testing new Supabase database credentials...\n")
    success = test_connection()
    sys.exit(0 if success else 1)