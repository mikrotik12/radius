import psycopg2
import sys

# Using the exact connection string format from Supabase
# postgresql://postgres.uyguukzifczaigitzuol:[YOUR-PASSWORD]@aws-1-eu-west-1.pooler.supabase.com:5432/postgres
CONNECTION_STRING = "postgresql://postgres.uyguukzifczaigitzuol:Emmkash@20@aws-1-eu-west-1.pooler.supabase.com:5432/postgres"

# Also try with individual parameters
DB_HOST = "aws-1-eu-west-1.pooler.supabase.com"
DB_NAME = "postgres"
DB_USER = "postgres.uyguukzifczaigitzuol"
DB_PASS = "Emmkash@20"
DB_PORT = 5432

def test_with_connection_string():
    print("Testing with connection string...")
    try:
        conn = psycopg2.connect(CONNECTION_STRING)
        print("✓ Connection successful with connection string!")
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        if version:
            print(f"PostgreSQL version: {version[0]}")
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"✗ Connection failed with connection string: {e}")
        return False

def test_with_individual_params():
    print("Testing with individual parameters...")
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT
        )
        print("✓ Connection successful with individual parameters!")
        cur = conn.cursor()
        cur.execute("SELECT current_database(), current_user;")
        result = cur.fetchone()
        if result:
            print(f"Database: {result[0]}")
            print(f"User: {result[1]}")
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"✗ Connection failed with individual parameters: {e}")
        return False

def check_special_characters():
    print("Checking for special characters in password...")
    password = "Emmkash@20"
    print(f"Password contains special characters: {password}")
    print("Note: '@' symbol in password might need URL encoding in connection strings")
    # URL encoded version of the password (Emmkash@20 becomes Emmkash%4020)
    encoded_password = "Emmkash%4020"
    encoded_connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    print(f"Try with URL encoded password: {encoded_connection_string}")
    return encoded_connection_string

def test_with_encoded_password():
    print("Testing with URL encoded password...")
    try:
        # URL encoded version of Emmkash@20 is Emmkash%4020
        encoded_connection_string = "postgresql://postgres.uyguukzifczaigitzuol:Emmkash%4020@aws-1-eu-west-1.pooler.supabase.com:5432/postgres"
        conn = psycopg2.connect(encoded_connection_string)
        print("✓ Connection successful with URL encoded password!")
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        if version:
            print(f"PostgreSQL version: {version[0]}")
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"✗ Connection failed with URL encoded password: {e}")
        return False

if __name__ == "__main__":
    print("Supabase Database Connection Test")
    print("=" * 40)
    
    # Check for special characters
    check_special_characters()
    print()
    
    # Test different connection methods
    results = []
    results.append(test_with_connection_string())
    print()
    results.append(test_with_individual_params())
    print()
    results.append(test_with_encoded_password())
    
    print("\n" + "=" * 40)
    if any(results):
        print("✅ At least one connection method worked!")
    else:
        print("❌ All connection methods failed. Please check your credentials.")
        print("\nTroubleshooting tips:")
        print("1. Verify your password is correct: Emmkash@20")
        print("2. Check if your Supabase project is active")
        print("3. Ensure your IP address is allowed in Supabase settings")
        print("4. Try resetting your database password in Supabase dashboard")