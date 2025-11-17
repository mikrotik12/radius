import os

print("Checking for database-related environment variables:")
print("=" * 50)

# Check for common database environment variables
env_vars = ['DATABASE_URL', 'PGUSER', 'PGPASSWORD', 'PGHOST', 'PGDATABASE', 'PGPORT']

for var in env_vars:
    value = os.environ.get(var)
    if value:
        # Mask password values
        if 'PASSWORD' in var.upper():
            print(f"{var}: {'*' * len(value)}")
        else:
            print(f"{var}: {value}")
    else:
        print(f"{var}: Not set")

print("\nAll environment variables containing 'DATABASE' or 'POSTGRES':")
print("=" * 50)
for key, value in os.environ.items():
    if 'DATABASE' in key.upper() or 'POSTGRES' in key.upper():
        # Mask password values
        if 'PASSWORD' in key.upper():
            print(f"{key}: {'*' * len(value)}")
        else:
            print(f"{key}: {value}")