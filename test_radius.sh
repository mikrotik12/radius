#!/bin/sh

# Simple test script for RADIUS server

echo "Testing RADIUS authentication..."

# Check if radclient is installed
if ! command -v radclient >/dev/null 2>&1; then
    echo "Error: radclient not found. Please install FreeRADIUS client utilities."
    exit 1
fi

# Test with default credentials
echo "User-Name=testuser,User-Password=testpassword" | radclient localhost:1812 auth your_shared_secret_here

echo "Test completed. Check output above for authentication result."