@echo off
echo Testing RADIUS authentication...

REM Test with default credentials
echo User-Name=testuser,User-Password=testpassword | radclient.exe localhost:1812 auth your_shared_secret_here

echo Test completed. Check output above for authentication result.
pause