import psycopg2
import urllib.parse
import os

# Clear any potential environment variables that might interfere
if 'PGUSER' in os.environ:
    print(f"Found PGUSER environment variable: {os.environ['PGUSER']}")
    del os.environ['PGUSER']

if 'PGPASSWORD' in os.environ:
    print(f"Found PGPASSWORD environment variable: {'*' * len(os.environ['PGPASSWORD'])}")
    del os.environ['PGPASSWORD']

# Database configuration - using a new approach
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_with_clean_environment():
    print("Testing with clean environment")
    print("=" * 30)
    
    try:
        # Use dsn parameter which is more explicit
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        dsn = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        print(f"DSN: {dsn}")
        
        conn = psycopg2.connect(
            dsn=dsn,
            sslmode='require'
        )
        print("✓ Connection successful!")
        
        cur = conn.cursor()
        cur.execute("SELECT current_user, current_database();")
        result = cur.fetchone()
        if result:
            print(f"Authenticated as: {result[0]}")
            print(f"Connected to database: {result[1]}")
        
        cur.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

def test_alternative_approach():
    print("\nTesting alternative approach")
    print("=" * 25)
    
    try:
        # Try with individual parameters and explicit SSL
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
        cur.execute("SELECT current_user, current_database();")
        result = cur.fetchone()
        if result:
            print(f"Authenticated as: {result[0]}")
            print(f"Connected to database: {result[1]}")
        
        cur.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

if __name__ == "__main__":
    print("Environment variables check:")
    env_vars = ['PGUSER', 'PGPASSWORD', 'PGHOST', 'PGDATABASE', 'PGPORT']
    for var in env_vars:
        if var in os.environ:
            value = os.environ[var]
            if var == 'PGPASSWORD':
                value = '*' * len(value)
            print(f"  {var}: {value}")
        else:
            print(f"  {var}: Not set")
    
    print()
    
    success1 = test_with_clean_environment()
    success2 = test_alternative_approach()
    
    if success1 or success2:
        print("\n🎉 At least one approach worked!")
    else:
        print("\n❌ All approaches failed. Consider:")
        print("1. Resetting your database password in Supabase dashboard")
        print("2. Checking if your IP is whitelisted")
        print("3. Verifying the exact username in your Supabase dashboard")