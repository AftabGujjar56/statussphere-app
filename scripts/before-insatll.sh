#!/bin/bash
echo "Cleaning up old containers..."
# Stop and remove the existing container if it exists
docker stop statussphere-app || true
docker rm statussphere-app || true
# Remove old dangling images to save space
docker image prune -f || true