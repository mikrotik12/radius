FROM alpine:latest

# Install FreeRADIUS and PostgreSQL client
RUN apk add --no-cache freeradius freeradius-radclient freeradius-postgresql postgresql-client

# Install Python and Flask for web interface
RUN apk add --no-cache python3 py3-pip

# Install Python packages
RUN pip3 install flask psycopg2-binary

# Copy configuration files
COPY ./radiusd.conf /etc/raddb/radiusd.conf
COPY ./clients.conf /etc/raddb/clients.conf
COPY ./users /etc/raddb/users

# Copy web application files
COPY ./web/ /app/web/
COPY ./start.sh /app/start.sh
RUN chmod +x /app/start.sh

# Expose RADIUS ports and web interface port
EXPOSE 1812/udp 1813/udp 5000

WORKDIR /app

# Run start script
CMD ["/app/start.sh"]