@echo off
echo Starting RADIUS Server Test Environment
echo ======================================

echo Building Docker image...
docker build -t radius-server .

echo Starting Docker container...
docker run --name radius-test -p 1812:1812/udp -p 1813:1813/udp -p 5000:5000 -d radius-server

echo.
echo RADIUS server is now running!
echo.
echo Web Interface: http://localhost:5000
echo RADIUS Auth Port: 1812/UDP
echo RADIUS Acct Port: 1813/UDP
echo.
echo To test RADIUS authentication, run the following command in another terminal:
echo echo "User-Name=testuser,User-Password=testpassword" ^| radclient localhost:1812 auth testing123
echo.
echo To stop the server, run: docker stop radius-test ^&^& docker rm radius-test
echo.
echo Press any key to continue...
pause >nul