# Supabase Database Connection Troubleshooting

## Current Issue
Despite using the correct credentials, the connection to your Supabase database is failing with:
```
FATAL: password authentication failed for user "postgres"
```

This indicates that PostgreSQL is trying to authenticate as "postgres" instead of "postgres".

## Verification Steps

### 1. Double-check Credentials
Verify these exact values in your Supabase dashboard:
- **Connection String**: `postgresql://postgres:[YOUR-PASSWORD]@db.yzepqnmbdcvnwevnwfke.supabase.co:5432/postgres`
- **Username**: `postgres` (not just `postgres`)
- **Password**: `Mtaani2{54`
- **Host**: `db.yzepqnmbdcvnwevnwfke.supabase.co`
- **Port**: `5432`
- **Database**: `postgres`

### 2. Check Supabase Dashboard
1. Go to your Supabase project
2. Navigate to **Settings > Database**
3. Verify the **Connection String** details
4. Check **Network Restrictions** - ensure your IP is allowed
5. Try resetting your password

### 3. Test with psql Command Line
Test the connection using the PostgreSQL command line tool:
```bash
psql "postgresql://postgres:Mtaani2{54@db.yzepqnmbdcvnwevnwfke.supabase.co:5432/postgres"
```

Note: You may need to escape the `@` symbol in the password:
```bash
psql "postgresql://postgres:Emmkash%4020@db.yzepqnmbdcvnwevnwfke.supabase.co:5432/postgres"
```

### 4. Check for Conflicting Configurations
- Ensure no `.pgpass` file is overriding credentials
- Check environment variables `PGUSER` and `PGPASSWORD`
- Verify no other PostgreSQL configuration files are interfering

## Potential Solutions

### Solution 1: Reset Database Password
1. In Supabase dashboard, go to **Settings > Database**
2. Click **Reset Password**
3. Set a new password without special characters (e.g., `Emmkash2025`)
4. Update all configuration files with the new password

### Solution 2: Use Direct Connection Instead of Pooler
Instead of using the session pooler, try the direct connection:
- **Host**: Your Supabase project's direct hostname (find in dashboard)
- **Port**: Usually `5432`

### Solution 3: Check Network Restrictions
1. In Supabase dashboard, go to **Settings > Database**
2. Check **Network Restrictions** section
3. Ensure your IP address is whitelisted
4. Try adding `0.0.0.0/0` temporarily for testing (not recommended for production)

## Using Local Testing Environment

While troubleshooting the Supabase connection, you can use the local testing environment:

1. Run `start_local_test.bat`
2. Access the web interface at `http://localhost:5000`
3. Test RADIUS functionality with local database
4. When Supabase is working, update configurations to use Supabase

## Configuration Files to Update When Supabase Works

Once you resolve the Supabase connection issue, update these files:

1. **web/app.py** - Database configuration section
2. **radiusd.conf** - SQL module configuration
3. **init_db.py** - Database connection settings

## Contact Supabase Support

If none of these solutions work:
1. Go to https://app.supabase.com/support
2. Provide:
   - Error message: `FATAL: password authentication failed for user "postgres"`
   - Connection string (without password)
   - Steps you've already tried