import psycopg2
import sys
import urllib.parse

# Database configuration - using the EXACT credentials from your Supabase dashboard
DB_HOST = 'aws-1-us-west-1.pooler.supabase.com'
DB_NAME = 'postgres'
DB_USER = 'postgres.yzepqnmbdcvnwevnwfke'
DB_PASS = 'Mtaani2{54'
DB_PORT = 5432  # Note: this is an integer, not a string

def init_database():
    try:
        # Use properly encoded connection string to handle special characters
        encoded_password = urllib.parse.quote_plus(DB_PASS)
        connection_string = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        
        # Connect to the database with SSL (as shown in your dashboard)
        conn = psycopg2.connect(
            connection_string,
            sslmode='require'
        )
        cur = conn.cursor()
        
        # Create radius_users table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS radius_users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(64) UNIQUE NOT NULL,
                password VARCHAR(64) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        
        # Create radius_clients table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS radius_clients (
                id SERIAL PRIMARY KEY,
                name VARCHAR(64) UNIQUE NOT NULL,
                ip_address VARCHAR(64) NOT NULL,
                secret VARCHAR(64) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        
        # Insert default user if not exists
        cur.execute("""
            INSERT INTO radius_users (username, password) 
            VALUES ('testuser', '5ebe2294ecd0e0f08eab7690d2a6ee69') 
            ON CONFLICT (username) DO NOTHING;
        """)
        
        # Insert default client if not exists
        cur.execute("""
            INSERT INTO radius_clients (name, ip_address, secret) 
            VALUES ('mikrotik_router', '0.0.0.0/0', 'your_shared_secret_here') 
            ON CONFLICT (name) DO NOTHING;
        """)
        
        # Commit changes
        conn.commit()
        print("Database initialized successfully!")
        
        # Show tables
        cur.execute("SELECT * FROM radius_users;")
        users = cur.fetchall()
        print("\nUsers table:")
        for user in users:
            print(user)
            
        cur.execute("SELECT * FROM radius_clients;")
        clients = cur.fetchall()
        print("\nClients table:")
        for client in clients:
            print(client)
        
        # Close connection
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        print("\nPlease check:")
        print("1. Your password is correct")
        print("2. Your IP is whitelisted in Supabase Network Restrictions")
        print("3. Consider resetting your database password in Supabase dashboard")
        sys.exit(1)

if __name__ == "__main__":
    init_database()