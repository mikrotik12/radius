import psycopg2

# EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-eu-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.uyguukzifczaigitzuol'
DB_PASS = 'Emmkash@20'
DB_PORT = 5432

def test_explicit_parameters():
    print("Testing Explicit Parameters Approach")
    print("=" * 35)
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"Password: {DB_PASS}")
    print(f"Port: {DB_PORT}")
    print()
    
    try:
        # Method 1: Very explicit parameters
        print("Method 1: Very explicit parameters")
        conn = psycopg2.connect(
            host=str(DB_HOST),
            database=str(DB_NAME),
            user=str(DB_USER),
            password=str(DB_PASS),
            port=int(DB_PORT),
            sslmode='require'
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
        
    except Exception as e:
        print(f"✗ Method 1 failed: {e}")
        
        # Method 2: Try with different SSL mode
        try:
            print("\nMethod 2: Different SSL mode")
            conn = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASS,
                port=DB_PORT,
                sslmode='prefer'  # Try 'prefer' instead of 'require'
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
            
        except Exception as e2:
            print(f"✗ Method 2 failed: {e2}")
            
            # Method 3: Try without SSL first
            try:
                print("\nMethod 3: Without SSL")
                conn = psycopg2.connect(
                    host=DB_HOST,
                    database=DB_NAME,
                    user=DB_USER,
                    password=DB_PASS,
                    port=DB_PORT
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
                
            except Exception as e3:
                print(f"✗ Method 3 failed: {e3}")
                return False

if __name__ == "__main__":
    success = test_explicit_parameters()
    if success:
        print("\n🎉 Explicit parameters approach worked!")
    else:
        print("\n❌ All explicit parameters approaches failed.")