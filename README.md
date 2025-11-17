# RADIUS Server for MikroTik Authentication with Web Interface

This project sets up a RADIUS server using FreeRADIUS that can be deployed on Fly.io to handle authentication for MikroTik routers. It includes a web interface for easy management of users and clients, with data stored in a PostgreSQL database.

## Prerequisites

1. [Fly.io account](https://fly.io/)
2. [Fly CLI installed](https://fly.io/docs/getting-started/installing-flyctl/)
3. Docker (optional, for local testing)

## Files Included

- `Dockerfile`: Defines the Docker image with FreeRADIUS and web interface
- `radiusd.conf`: Main FreeRADIUS configuration file with PostgreSQL integration
- `clients.conf`: Defines clients (MikroTik routers) that can connect
- `web/`: Directory containing the web interface application
- `fly.toml`: Fly.io deployment configuration
- `init_db.py`: Script to initialize the PostgreSQL database
- Local testing files for development

## Database Setup Options

### Option 1: Local Testing (Recommended for initial testing)
A local PostgreSQL database is available for testing:
- Run `start_local_test.bat` to start local environment
- Access web interface at http://localhost:5000

### Option 2: Supabase PostgreSQL (For production deployment)
**Note**: There are currently connection issues with the Supabase database that need to be resolved. 
See `DATABASE_CONNECTION_RESOLUTION.md` for detailed troubleshooting steps.

The project is configured to use your Supabase database:
- Host: db.yzepqnmbdcvnwevnwfke.supabase.co
- Port: 5432
- Database: postgres
- User: postgres
- Password: Mtaani2{54

Run the database initialization script to create the required tables:
```
python init_db.py
```

## Configuration

### 1. Update Database Credentials

If you need to change the database credentials, update them in:
- `web/app.py` (in the DB_* variables)
- `radiusd.conf` (in the sql module section)
- `init_db.py` (in the DB_* variables)

### 2. Web Interface

The web interface is accessible on port 5000 and includes:
- User management (add/view users)
- Client management (add/view RADIUS clients)
- Simple dashboard with server information

## Local Testing

For local testing without Supabase:

1. Run the local test environment:
   ```
   start_local_test.bat
   ```

2. Access the web interface at:
   ```
   http://localhost:5000
   ```

3. Test RADIUS authentication:
   ```
   echo "User-Name=testuser,User-Password=testpassword" | radclient localhost:1812 auth testing123
   ```

## Deployment to Fly.io

1. Install the Fly CLI and log in:
   ```
   fly auth login
   ```

2. Launch the app (from the project directory):
   ```
   fly launch
   ```
   - Choose a unique app name
   - Select a region close to your MikroTik router
   - Skip deploying for now when prompted

3. Allocate a dedicated IPv4 address (required for UDP):
   ```
   fly ips allocate-v4
   ```

4. Deploy the application:
   ```
   fly deploy
   ```

## MikroTik Configuration

Configure your MikroTik router to use the RADIUS server:

1. Go to **IP > AAA** and enable RADIUS
2. Go to **System > Users > RADIUS** and add a new RADIUS server:
   - Address: Your Fly.io app IP address
   - Authentication Port: 1812
   - Accounting Port: 1813
   - Secret: Same as configured in the clients table

## Web Interface Access

After deployment, access the web interface at:
- `http://your-app-name.fly.dev` or
- `http://your-fly-io-ip-address`

The web interface allows you to:
1. Manage users (add, view)
2. Manage clients (add, view)
3. Monitor server information

## Troubleshooting

See `DATABASE_CONNECTION_RESOLUTION.md` for detailed troubleshooting steps for Supabase database connection issues.

## Logs and Monitoring

View logs:
```
fly logs
```