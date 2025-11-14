#!/bin/bash

# Medical AI Assistant - Docker Quick Start Script
# This script provides easy Docker management commands

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to print colored messages
print_message() {
    echo -e "${2}${1}${NC}"
}

# Function to check if Docker is installed
check_docker() {
    if ! command -v docker &> /dev/null; then
        print_message "❌ Docker is not installed. Please install Docker first." "$RED"
        echo "Visit: https://www.docker.com/products/docker-desktop"
        exit 1
    fi

    if ! command -v docker-compose &> /dev/null; then
        print_message "❌ Docker Compose is not installed." "$RED"
        exit 1
    fi

    print_message "✅ Docker and Docker Compose are installed" "$GREEN"
}

# Function to check .env file
check_env() {
    if [ ! -f ".env" ]; then
        print_message "⚠️  Warning: .env file not found!" "$YELLOW"
        echo "Please create a .env file with your Azure OpenAI credentials."
        echo ""
        echo "Example .env file:"
        echo "AZURE_OPENAI_API_KEY=your_key_here"
        echo "AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/"
        echo "AZURE_OPENAI_API_VERSION=2024-12-01-preview"
        echo "AZURE_OPENAI_MINI_DEPLOYMENT=your_deployment_name"
        exit 1
    fi
    print_message "✅ .env file found" "$GREEN"
}

# Function to display usage
usage() {
    echo "Medical AI Assistant - Docker Management Script"
    echo ""
    echo "Usage: $0 [command]"
    echo ""
    echo "Commands:"
    echo "  start     - Start the application (build if needed)"
    echo "  stop      - Stop the application"
    echo "  restart   - Restart the application"
    echo "  logs      - View application logs"
    echo "  build     - Build the Docker image"
    echo "  clean     - Stop and remove containers"
    echo "  status    - Check application status"
    echo "  help      - Show this help message"
    echo ""
}

# Main script
case "${1:-}" in
    start)
        print_message "🏥 Starting Medical AI Assistant..." "$BLUE"
        check_docker
        check_env
        docker-compose up -d
        print_message "✅ Application started successfully!" "$GREEN"
        echo ""
        print_message "🌐 Access the application at: http://localhost:8501" "$BLUE"
        echo ""
        echo "To view logs, run: $0 logs"
        ;;

    stop)
        print_message "🛑 Stopping Medical AI Assistant..." "$YELLOW"
        docker-compose down
        print_message "✅ Application stopped" "$GREEN"
        ;;

    restart)
        print_message "🔄 Restarting Medical AI Assistant..." "$BLUE"
        docker-compose restart
        print_message "✅ Application restarted" "$GREEN"
        ;;

    logs)
        print_message "📋 Viewing logs (Ctrl+C to exit)..." "$BLUE"
        docker-compose logs -f
        ;;

    build)
        print_message "🔨 Building Docker image..." "$BLUE"
        check_docker
        check_env
        docker-compose build
        print_message "✅ Build complete" "$GREEN"
        ;;

    clean)
        print_message "🧹 Cleaning up containers and volumes..." "$YELLOW"
        docker-compose down -v
        print_message "✅ Cleanup complete" "$GREEN"
        ;;

    status)
        print_message "📊 Application Status:" "$BLUE"
        docker-compose ps
        ;;

    help|--help|-h)
        usage
        ;;

    *)
        print_message "❌ Unknown command: ${1:-}" "$RED"
        echo ""
        usage
        exit 1
        ;;
esac
