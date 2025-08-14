#!/bin/bash
set -e

echo "Starting deployment..."

# Install dependencies
pip install -r requirements.txt

# Run database migrations
alembic upgrade head

# Run tests
pytest

# Start the application
exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
