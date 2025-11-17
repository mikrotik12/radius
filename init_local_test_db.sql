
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
