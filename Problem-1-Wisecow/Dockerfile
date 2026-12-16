
#selects the base image
FROM debian:bookworm-slim

# Install application dependencies 
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    fortune-mod \
    fortunes-min \
    cowsay \
    netcat-openbsd \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Make fortune and cowsay available in PATH
ENV PATH="/usr/games:${PATH}"

# Create application directory
WORKDIR /app

# Copy the application script
COPY wisecow.sh .

# Make the script executable
RUN chmod +x wisecow.sh

# Application listens on port 4499
EXPOSE 4499

# Start the application
CMD ["./wisecow.sh"]
