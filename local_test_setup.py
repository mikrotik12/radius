import subprocess
import time
import sys
import os

def create_local_test_environment():
    """Create a local Docker Compose environment for testing"""
    docker_compose_content = """
version: '3.8'

services:
  postgres:
    image: postgres:13
    environment:
      POSTGRES_DB: radius_db
      POSTGRES_USER: radius_user
      POSTGRES_PASSWORD: radius_pass
    ports:
      - "5433:5432"  # Use different port to avoid conflicts
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init_local_test_db.sql:/docker-entrypoint-initdb.d/init.sql

  radius-server:
    build: .
    depends_on:
      - postgres
    ports:
      - "1812:1812/udp"
      - "1813:1813/udp"
      - "5000:5000"
    environment:
      - DB_HOST=postgres
      - DB_NAME=radius_db
      - DB_USER=radius_user
      - DB_PASS=radius_pass
      - DB_PORT=5432

volumes:
  postgres_data:
"""
    
    with open("docker-compose-local-test.yml", "w") as f:
        f.write(docker_compose_content)
    
    # Create SQL initialization script
    sql_content = """
-- Create tables for local testing
CREATE TABLE IF NOT EXISTS radius_users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    password VARCHAR(64) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS radius_clients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(64) NOT NULL,
    ip_address VARCHAR(64) NOT NULL,
    secret VARCHAR(64) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert test data
INSERT INTO radius_users (username, password) VALUES 
('testuser', '5ebe2294ecd0e0f08eab7690d2a6ee69'),
('admin', '21232f297a57a5a743894a0e4a801fc3')
ON CONFLICT (username) DO NOTHING;

INSERT INTO radius_clients (name, ip_address, secret) VALUES 
('local_test_client', '127.0.0.1', 'testing123')
ON CONFLICT (name) DO NOTHING;
"""
    
    with open("init_local_test_db.sql", "w") as f:
        f.write(sql_content)
    
    print("✓ Created local test environment files")
    print("  - docker-compose-local-test.yml")
    print("  - init_local_test_db.sql")

def update_web_app_for_local_testing():
    """Update web app to use local database for testing"""
    # Read the current web app
    with open("web/app.py", "r") as f:
        content = f.read()
    
    # Add local testing configuration
    local_config = """
# Local testing configuration (uncomment for local testing)
# DB_HOST = 'localhost'
# DB_NAME = 'radius_db'
# DB_USER = 'radius_user'
# DB_PASS = 'radius_pass'
# DB_PORT = '5433'
"""
    
    # Insert after the existing database configuration
    updated_content = content.replace(
        "# Database configuration - using the correct Supabase credentials",
        "# Database configuration - using the correct Supabase credentials" + local_config
    )
    
    with open("web/app.py", "w") as f:
        f.write(updated_content)
    
    print("✓ Updated web app for local testing")

def create_local_test_script():
    """Create a script to run local tests"""
    script_content = """
#!/bin/bash
echo "Starting local RADIUS server test environment..."
echo "=============================================="

# Start the local test environment
docker-compose -f docker-compose-local-test.yml up -d

echo "Waiting for services to start..."
sleep 10

echo "Services started:"
docker-compose -f docker-compose-local-test.yml ps

echo ""
echo "Local RADIUS server is now running!"
echo "Web Interface: http://localhost:5000"
echo "RADIUS Auth Port: 1812/UDP"
echo "RADIUS Acct Port: 1813/UDP"
echo ""
echo "To stop the environment, run:"
echo "docker-compose -f docker-compose-local-test.yml down"
"""
    
    with open("start_local_test.bat", "w") as f:
        f.write(script_content)
    
    print("✓ Created local test startup script: start_local_test.bat")

def main():
    print("Creating Local Test Environment for RADIUS Server")
    print("=" * 50)
    
    try:
        create_local_test_environment()
        update_web_app_for_local_testing()
        create_local_test_script()
        
        print("\n🎉 Local test environment created successfully!")
        print("\nTo run the local test:")
        print("1. Run 'start_local_test.bat'")
        print("2. Open browser to http://localhost:5000")
        print("3. Test RADIUS functionality")
        print("4. Stop with 'docker-compose -f docker-compose-local-test.yml down'")
        
    except Exception as e:
        print(f"✗ Error creating local test environment: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()