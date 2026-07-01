#!/bin/bash
echo "Pulling latest image from Docker Hub..."
# Manually replace YOUR_DOCKERHUB_USERNAME with your actual username string
docker pull aftabcyber/statussphere:latest

echo "Starting new container..."
docker run -d -p 5000:5000 --name statussphere-app --restart always aftabcyber/statussphere:latest