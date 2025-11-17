import psycopg2
import urllib.parse

DB_HOST = "aws-1-us-west-1.pooler.supabase.com"
DB_NAME = "postgres"
DB_USER = "postgres.yzepqnmbdcvnwevnwfke"
DB_PASS = "Mtaani2{54"
DB_PORT = 5432


def main():
    print("Attempting Supabase connection with new credentials...")
    encoded_password = urllib.parse.quote_plus(DB_PASS)
    dsn = f"postgresql://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    print(f"Host: {DB_HOST}")
    print(f"Database: {DB_NAME}")
    print(f"User: {DB_USER}")
    print(f"DSN: {dsn}")

    try:
        conn = psycopg2.connect(dsn, sslmode="require", connect_timeout=10)
        cur = conn.cursor()
        cur.execute("SELECT current_database(), current_user;")
        row = cur.fetchone()
        print("Connection successful!")
        print(f"current_database: {row[0]}")
        print(f"current_user: {row[1]}")
        cur.close()
        conn.close()
    except Exception as exc:
        print("Connection failed:")
        print(exc)


if __name__ == "__main__":
    main()


