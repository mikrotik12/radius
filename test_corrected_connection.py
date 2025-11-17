import psycopg2
import urllib.parse
import sys

# Database configuration - using the EXACT Supabase credentials from your provided connection string
DB_HOST = 'db.uyguukzifczaigitzuol.supabase.co'  # Direct connection host
DB_NAME = 'postgres'
DB_USER = 'postgres'  # Just 'postgres'
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_corrected_connection():
    print("Testing Corrected Supabase Database Connection")
    print("=" * 45)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    # Try multiple connection methods
    methods = [
        ("Direct connection string", f"postgresql://{DB_USER}:{urllib.parse.quote_plus(DB_PASS)}@{DB_HOST}:{DB_PORT}/{DB_NAME}"),
        ("Individual parameters", None)
    ]
    
    for method_name, connection_string in methods:
        print(f"Testing with {method_name}...")
        try:
            if connection_string:
                print(f"Connection string: {connection_string}")
                conn = psycopg2.connect(connection_string)
            else:
                conn = psycopg2.connect(
                    host=DB_HOST,
                    database=DB_NAME,
                    user=DB_USER,
                    password=DB_PASS,
                    port=DB_PORT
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
                
            cur.close()
            conn.close()
            
            print(f"\n🎉 {method_name} worked!")
            return True
            
        except Exception as e:
            print(f"✗ {method_name} failed: {e}")
            print()
    
    return False

def test_dns_resolution():
    """Test if we can resolve the hostname"""
    import socket
    print("Testing DNS resolution for the hostname...")
    try:
        ip = socket.gethostbyname(DB_HOST)
        print(f"✓ Hostname {DB_HOST} resolves to IP: {ip}")
        return True
    except Exception as e:
        print(f"✗ DNS resolution failed: {e}")
        return False

if __name__ == "__main__":
    print("DNS Resolution Test:")
    test_dns_resolution()
    print()
    
    success = test_corrected_connection()
    if success:
        print("\n✅ Supabase database connection is now working!")
        print("You can now run 'python init_db.py' to initialize the database tables.")
    else:
        print("\n❌ Connection still failing. Please check:")
        print("1. Your password is correct: Emmkash@20")
        print("2. Your Supabase project is active")
        print("3. Your IP is whitelisted in Supabase Network Restrictions")
        print("4. The hostname is correct: db.uyguukzifczaigitzuol.supabase.co")