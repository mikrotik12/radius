#!/bin/sh

# Start RADIUS server in background
radiusd -f -l stdout &

# Start web interface
python3 web/app.py