# Installation Guide - Solana Blockchain Token Platform

This guide provides detailed installation instructions for Solana Blockchain Token Platform.

## System Requirements

- **OS**: Linux, macOS, or Windows
- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: 2GB free space
- **Network**: Internet connection for downloading dependencies

## Prerequisites

### Python 3.11+
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install python3.11 python3.11-pip python3.11-venv

# macOS (with Homebrew)
brew install python@3.11

# Windows
# Download from https://www.python.org/downloads/
```

### PostgreSQL
```bash
# Ubuntu/Debian
sudo apt install postgresql postgresql-contrib

# macOS
brew install postgresql
brew services start postgresql

# Windows
# Download from https://www.postgresql.org/download/
```

### Redis (Optional)
```bash
# Ubuntu/Debian
sudo apt install redis-server

# macOS
brew install redis
brew services start redis
```

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/DevTyler-NeuroNetxAI/solana-blockchain-token-platform.git
cd solana blockchain token platform
```

### 2. Environment Setup

```bash
# Copy the environment template
cp .env.template .env

# Edit the environment file with your settings
nano .env  # or use your preferred editor
```

### 3. Configure Environment Variables

Edit the `.env` file and set the following required variables:

```bash
# Application
APP_NAME="Your App Name"
ENVIRONMENT=development

# Database
DATABASE_URL=postgresql://username:password@localhost:5432/database_name

# Security
SECRET_KEY=your-secret-key-here
```

### 4. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # For development
```

### 5. Database Setup

```bash
# Create database
createdb your_database_name

# Run migrations
alembic upgrade head

# (Optional) Load sample data
python scripts/load_sample_data.py
```

### 6. Initialize the Application

```bash
# Run the application
python main.py

# Or in development mode
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 7. Verify Installation

```bash
# Check application health
curl http://localhost:8000/health

# Expected response:
# {"status": "healthy", "timestamp": "..."}

# Open in browser (if applicable)
open http://localhost:8000
```

## Troubleshooting

### Common Issues

#### Database Connection Errors
- Ensure PostgreSQL is running
- Verify DATABASE_URL in .env file
- Check database credentials and permissions

#### Module Import Errors
- Ensure virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`

#### Permission Errors
- Check file permissions on project directory
- Ensure Python has write access to log directories

### Getting Help

If you encounter issues:

1. Check the logs for error messages
2. Verify all environment variables are set correctly
3. Ensure all prerequisites are installed
4. Check the [Development Guide](./DEVELOPMENT.md) for additional help
5. Create an issue with detailed error information

## Next Steps

After successful installation:

1. Read the [Development Guide](./DEVELOPMENT.md)
2. Check the [API Documentation](./docs/API.md)
3. Review the [Deployment Guide](./docs/DEPLOYMENT.md)

---

*Auto-generated installation guide. Update as needed.*
