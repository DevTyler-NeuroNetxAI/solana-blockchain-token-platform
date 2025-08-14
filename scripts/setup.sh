#!/bin/bash
set -e

echo "Setting up Solana Blockchain Token Platform development environment..."

# Create virtual environment
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Set up pre-commit hooks
pre-commit install

# Copy environment file
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env file. Please update with your configuration."
fi

# Initialize database
alembic upgrade head

echo "Setup complete! Run 'source venv/bin/activate' to activate the virtual environment."
echo "Then run 'uvicorn app.main:app --reload' to start the development server."
