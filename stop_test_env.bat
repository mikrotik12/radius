@echo off
echo Stopping RADIUS Server Test Environment
echo ======================================

echo Stopping Docker container...
docker stop radius-test

echo Removing Docker container...
docker rm radius-test

echo.
echo RADIUS server test environment has been stopped and removed.
echo.
echo Press any key to continue...
pause >nul