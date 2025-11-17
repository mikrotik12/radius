import psycopg2
import urllib.parse

# EXACT connection string from your Supabase dashboard
CONNECTION_STRING = "postgresql://postgres.uyguukzifczaigitzuol:Emmkash@20@aws-1-eu-west-1.pooler.supabase.com:5432/postgres"

def test_connection_string_approach():
    print("Testing Connection String Approach (Like WinCrush)")
    print("=" * 50)
    print(f"Connection string: {CONNECTION_STRING}")
    print()
    
    try:
        # Method 1: Direct connection string (like WinCrush)
        print("Method 1: Direct connection string")
        conn = psycopg2.connect(CONNECTION_STRING)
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
        
        # Method 2: Connection string with SSL
        try:
            print("\nMethod 2: Connection string with SSL")
            conn = psycopg2.connect(
                CONNECTION_STRING,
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
            
        except Exception as e2:
            print(f"✗ Method 2 failed: {e2}")
            
            # Method 3: URL encoded connection string
            try:
                print("\nMethod 3: URL encoded connection string")
                # URL encode the password part
                encoded_password = urllib.parse.quote_plus("Emmkash@20")
                encoded_connection_string = f"postgresql://postgres.uyguukzifczaigitzuol:{encoded_password}@aws-1-eu-west-1.pooler.supabase.com:5432/postgres"
                print(f"Encoded connection string: {encoded_connection_string}")
                
                conn = psycopg2.connect(encoded_connection_string)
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
    success = test_connection_string_approach()
    if success:
        print("\n🎉 Connection string approach worked!")
    else:
        print("\n❌ All connection string approaches failed.")