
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
