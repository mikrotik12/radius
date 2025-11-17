import socket
import sys

# List of possible hostname formats to test
possible_hosts = [
    "db.uyguukzifczaigitzuol.supabase.co",
    "db.uyguukzifczaigitzuol.supabase.com",
    "uyguukzifczaigitzuol.supabase.co",
    "uyguukzifczaigitzuol.db.supabase.co",
    "postgres.supabase.co"
]

def test_hostnames():
    print("Testing different hostname formats...")
    print("=" * 40)
    
    for host in possible_hosts:
        print(f"Testing: {host}")
        try:
            ip = socket.gethostbyname(host)
            print(f"  ✓ Resolves to: {ip}")
        except Exception as e:
            print(f"  ✗ Failed: {e}")
        print()

if __name__ == "__main__":
    test_hostnames()