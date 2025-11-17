import psycopg2
import urllib.parse
import sys

# Database configuration - using IPv6 address
DB_HOST = '2a05:d018:135e:1620:e0a0:12d1:d5e8:a1a2'  # IPv6 address
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_ipv6_connection():
    print("Testing IPv6 Connection to Supabase Database")
    print("=" * 45)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    try:
        # Use IPv6 address in connection string
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@[{DB_HOST}]:{DB_PORT}/{DB_NAME}"
        print(f"Connection string: {connection_string}")
        print()
        
        print("Testing connection...")
        conn = psycopg2.connect(connection_string)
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
        
        print("\n🎉 IPv6 connection test completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

if __name__ == "__main__":
    success = test_ipv6_connection()
    if not success:
        print("\n❌ IPv6 connection failed. This might be because:")
        print("1. Your system doesn't support IPv6")
        print("2. Your network blocks IPv6 connections")
        print("3. The IPv6 address has changed")
        print("4. Your password is incorrect")