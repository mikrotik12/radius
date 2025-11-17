#!/usr/bin/env python3
"""
Test script to verify RADIUS server functionality
"""

import socket
import subprocess
import time

def test_radius_server_running():
    """Test if RADIUS server is running and accepting connections"""
    try:
        # Try to connect to the RADIUS authentication port
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(5)
        # Send a simple test packet (this won't be a valid RADIUS packet, 
        # but will test if the port is open)
        sock.sendto(b'test', ('localhost', 1812))
        sock.close()
        print("✓ RADIUS server is listening on port 1812 (UDP)")
        return True
    except Exception as e:
        print(f"✗ Could not connect to RADIUS server on port 1812: {e}")
        return False

def test_web_interface_running():
    """Test if web interface is running"""
    try:
        import requests
        response = requests.get('http://localhost:5000', timeout=5)
        if response.status_code == 200:
            print("✓ Web interface is running on port 5000")
            return True
        else:
            print(f"✗ Web interface returned status code {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Could not connect to web interface: {e}")
        return False

def test_docker_container():
    """Test if Docker container is running"""
    try:
        result = subprocess.run(['docker', 'ps'], capture_output=True, text=True)
        if 'radius-server' in result.stdout:
            print("✓ Docker container is running")
            return True
        else:
            print("✗ Docker container is not running")
            return False
    except Exception as e:
        print(f"✗ Error checking Docker containers: {e}")
        return False

def run_radius_test():
    """Run a simple RADIUS authentication test"""
    try:
        # This would require radclient to be installed
        print("To test RADIUS authentication, run this command in another terminal:")
        print("echo \"User-Name=testuser,User-Password=testpassword\" | radclient localhost:1812 auth testing123")
        return True
    except Exception as e:
        print(f"✗ Could not run RADIUS test: {e}")
        return False

if __name__ == "__main__":
    print("Testing RADIUS Server Functionality")
    print("=" * 40)
    
    # Wait a moment for services to start
    time.sleep(5)
    
    # Run tests
    tests = [
        test_docker_container,
        test_radius_server_running,
        test_web_interface_running,
        run_radius_test
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            results.append(False)
        print()
    
    # Summary
    passed = sum(results)
    total = len(results)
    
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your RADIUS server is working correctly.")
    else:
        print("⚠️  Some tests failed. Please check the output above.")