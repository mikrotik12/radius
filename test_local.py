import subprocess
import time
import threading
import requests

def start_radius_server():
    """Start the RADIUS server in a separate thread"""
    try:
        # Build the Docker image
        print("Building Docker image...")
        subprocess.run(["docker", "build", "-t", "radius-server", "."], check=True)
        
        # Run the Docker container
        print("Starting RADIUS server container...")
        subprocess.run([
            "docker", "run", "--name", "radius-test", "-p", "1812:1812/udp", 
            "-p", "1813:1813/udp", "-p", "5000:5000", "-d", "radius-server"
        ], check=True)
        
        print("RADIUS server started successfully!")
        print("Access the web interface at: http://localhost:5000")
        print("Test RADIUS authentication with: echo \"User-Name=testuser,User-Password=testpassword\" | radclient localhost:1812 auth testing123")
        
        # Keep container running
        while True:
            time.sleep(1)
            
    except subprocess.CalledProcessError as e:
        print(f"Error starting RADIUS server: {e}")
    except KeyboardInterrupt:
        print("Stopping RADIUS server...")
        subprocess.run(["docker", "stop", "radius-test"], check=True)
        subprocess.run(["docker", "rm", "radius-test"], check=True)

def test_web_interface():
    """Test if the web interface is accessible"""
    try:
        response = requests.get("http://localhost:5000", timeout=5)
        if response.status_code == 200:
            print("Web interface is accessible!")
            return True
        else:
            print(f"Web interface returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Could not access web interface: {e}")
        return False

if __name__ == "__main__":
    print("Starting local RADIUS server test...")
    
    # Start the server in a separate thread
    server_thread = threading.Thread(target=start_radius_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Wait a moment for the server to start
    time.sleep(10)
    
    # Test the web interface
    test_web_interface()
    
    print("\nRADIUS server is running locally!")
    print("Press Ctrl+C to stop the server")
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping RADIUS server...")
        subprocess.run(["docker", "stop", "radius-test"], check=True)
        subprocess.run(["docker", "rm", "radius-test"], check=True)
        print("RADIUS server stopped.")