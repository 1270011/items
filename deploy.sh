#!/bin/bash

# Startup Expense Tracker - Deployment Script

set -e

echo "🚀 Deploying Startup Expense Tracker..."
echo "======================================"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create data directory
mkdir -p data

# Set default environment variables if not set
export SECRET_KEY=${SECRET_KEY:-$(openssl rand -hex 32)}
export PERSON_A_NAME=${PERSON_A_NAME:-"Person A"}
export PERSON_B_NAME=${PERSON_B_NAME:-"Person B"}

echo "📋 Configuration:"
echo "  - Person A: $PERSON_A_NAME"
echo "  - Person B: $PERSON_B_NAME"
echo "  - Secret Key: ${SECRET_KEY:0:16}..."
echo ""

# Build and start the application
echo "🔨 Building and starting the application..."
docker-compose up --build -d

echo ""
echo "✅ Application deployed successfully!"
echo ""
echo "🌐 Access the application at: http://localhost:5000"
echo ""
echo "📊 Useful commands:"
echo "  - View logs: docker-compose logs -f"
echo "  - Stop application: docker-compose down"
echo "  - Restart application: docker-compose restart"
echo "  - Update application: docker-compose up --build -d"
echo ""
echo "💾 Database is stored in: ./data/"
echo ""
echo "🔧 To customize person names, set environment variables:"
echo "  export PERSON_A_NAME='Your Name'"
echo "  export PERSON_B_NAME='Partner Name'"
echo "  ./deploy.sh"