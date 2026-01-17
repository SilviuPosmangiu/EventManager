#!/bin/bash
set -e

echo "Restarting Docker containers for the Event Platform..."

# Oprire containere
docker-compose down

# Pornire cu rebuild
docker-compose up --build -d

echo "Docker containers restarted successfully."
