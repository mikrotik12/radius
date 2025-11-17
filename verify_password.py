import urllib.parse

# Test password encoding
password = "Mtaani2{54"
encoded_password = urllib.parse.quote_plus(password)

print("Password Verification")
print("=" * 20)
print(f"Original password: {password}")
print(f"Encoded password: {encoded_password}")
print()
print("Connection string components:")
print(f"User: postgres")
print(f"Host: db.yzepqnmbdcvnwevnwfke.supabase.co")
print(f"Port: 5432")
print(f"Database: postgres")
print()
print("Full connection string:")
print(f"postgresql://postgres:{encoded_password}@db.yzepqnmbdcvnwevnwfke.supabase.co:5432/postgres")

# Test if we can decode it back
try:
    decoded = urllib.parse.unquote_plus(encoded_password)
    print(f"\nDecoded back: {decoded}")
    print(f"Match: {decoded == password}")
except Exception as e:
    print(f"Decode error: {e}")