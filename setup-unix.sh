#!/bin/bash
# Solana Blockchain Token Platform - Automated Setup Script for Linux/macOS
# This script will install all prerequisites and set up the project automatically

set -e  # Exit on any error

echo "🚀 Setting up Solana Blockchain Token Platform..."
echo "📋 Detecting system and installing prerequisites..."

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Detect OS
if [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
    print_status "Detected macOS"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="linux"
    print_status "Detected Linux"
    # Detect Linux distribution
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        DISTRO=$ID
    fi
else
    print_error "Unsupported operating system: $OSTYPE"
    exit 1
fi

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to install package manager if needed
install_package_manager() {
    if [[ "$OS" == "macos" ]]; then
        if ! command_exists brew; then
            print_status "Installing Homebrew..."
            /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
            echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zshrc
            eval "$(/opt/homebrew/bin/brew shellenv)"
        fi
    elif [[ "$OS" == "linux" ]]; then
        if [[ "$DISTRO" == "ubuntu" ]] || [[ "$DISTRO" == "debian" ]]; then
            print_status "Updating package list..."
            sudo apt update
        elif [[ "$DISTRO" == "centos" ]] || [[ "$DISTRO" == "rhel" ]] || [[ "$DISTRO" == "fedora" ]]; then
            print_status "Updating package list..."
            if command_exists dnf; then
                sudo dnf update -y
            else
                sudo yum update -y
            fi
        fi
    fi
}

# Install Python and related tools
install_python() {
    print_status "Installing Python 3.11+..."
    
    if [[ "$OS" == "macos" ]]; then
        brew install python@3.11 postgresql redis
        brew services start postgresql
        brew services start redis
    elif [[ "$OS" == "linux" ]]; then
        if [[ "$DISTRO" == "ubuntu" ]] || [[ "$DISTRO" == "debian" ]]; then
            sudo apt install -y python3.11 python3.11-pip python3.11-venv python3.11-dev \
                postgresql postgresql-contrib redis-server build-essential libpq-dev git
            sudo systemctl start postgresql || print_warning "Failed to start PostgreSQL service"
            sudo systemctl enable postgresql || print_warning "Failed to enable PostgreSQL service"
            sudo systemctl start redis-server || print_warning "Failed to start Redis service"
            sudo systemctl enable redis-server || print_warning "Failed to enable Redis service"
        elif [[ "$DISTRO" == "centos" ]] || [[ "$DISTRO" == "rhel" ]] || [[ "$DISTRO" == "fedora" ]]; then
            if command_exists dnf; then
                sudo dnf install -y python3.11 python3.11-pip postgresql-server postgresql-contrib redis \
                    gcc gcc-c++ make libpq-devel git
            else
                sudo yum install -y python3.11 python3.11-pip postgresql-server postgresql-contrib redis \
                    gcc gcc-c++ make libpq-devel git
            fi
            sudo postgresql-setup initdb || print_warning "Failed to initialize PostgreSQL database"
            sudo systemctl start postgresql || print_warning "Failed to start PostgreSQL service"
            sudo systemctl enable postgresql || print_warning "Failed to enable PostgreSQL service"
            sudo systemctl start redis || print_warning "Failed to start Redis service"
            sudo systemctl enable redis || print_warning "Failed to enable Redis service"
        fi
    fi
    
    print_success "Python installation completed"
}

# Clone repository and set up Python virtual environment
setup_python_project() {
    print_status "Cloning repository..."
    
    # Clone the repository
    if [ ! -d "solana-blockchain-token-platform" ]; then
        git clone https://github.com/DevTyler-NeuroNetxAI/solana-blockchain-token-platform.git solana-blockchain-token-platform
    else
        print_warning "Directory solana-blockchain-token-platform already exists, skipping clone"
    fi
    
    # Change to project directory
    cd solana-blockchain-token-platform
    print_status "Setting up Python virtual environment..."
    
    # Clean up any existing virtual environment
    if [ -d "venv" ]; then
        print_status "Cleaning existing virtual environment..."
        rm -rf venv
    fi
    
    # Create virtual environment
    python3.11 -m venv venv
    source venv/bin/activate
    
    # Upgrade pip
    pip install --upgrade pip
    
    # Install dependencies
    print_status "Installing Python dependencies..."
    if [ -f "requirements.txt" ]; then
        pip install -r requirements.txt
    fi
    if [ -f "requirements-dev.txt" ]; then
        pip install -r requirements-dev.txt
    fi
    
    print_success "Python dependencies installed"
}

# Setup database
setup_database() {
    print_status "Setting up database..."
    
    # Create database
    if [[ "$OS" == "macos" ]]; then
        createdb solana-blockchain-token-platform_db 2>/dev/null || echo "Database may already exist"
    elif [[ "$OS" == "linux" ]]; then
        sudo -u postgres createdb solana-blockchain-token-platform_db 2>/dev/null || echo "Database may already exist"
        sudo -u postgres createuser solana-blockchain-token-platform_user 2>/dev/null || echo "User may already exist"
    fi
    
    print_success "Database setup completed"
}

# Generate environment configuration
setup_environment() {
    print_status "Setting up environment configuration..."
    
    if [ ! -f ".env" ]; then
        if [ -f ".env.template" ]; then
            cp .env.template .env
            print_success "Environment file created from template"
            print_warning "Please edit .env file with your specific configuration"
        elif [ -f ".env.example" ]; then
            cp .env.example .env
            print_success "Environment file created from example"
            print_warning "Please edit .env file with your specific configuration"
        fi
        
        # Update database URL if needed
        if [[ "$OS" == "linux" ]]; then
            sed -i "s/username:password@localhost/solana-blockchain-token-platform_user:password@localhost/g" .env 2>/dev/null || true
            sed -i "s/database_name/solana-blockchain-token-platform_db/g" .env 2>/dev/null || true
        else
            sed -i '' "s/database_name/solana-blockchain-token-platform_db/g" .env 2>/dev/null || true
        fi
    else
        print_warning ".env file already exists, skipping creation"
    fi
}

# Start the application
start_application() {
    print_status "Starting the application..."
    
    source venv/bin/activate
    echo ""
    echo "🎉 Setup completed! Your application is ready."
    echo ""
    echo "To start the application:"
    echo "  source venv/bin/activate"
    echo "  python main.py"
    echo ""
    echo "API will be available at: http://localhost:8000"
    echo "API Documentation: http://localhost:8000/docs"
    echo ""
}

# Main execution function
main() {
    print_status "Starting automated setup for Solana Blockchain Token Platform"
    
    # Install package manager
    install_package_manager
    
    # Install runtime and tools
    install_python
    
    # Clone project and setup dependencies (this changes to project directory)
    setup_python_project
    
    # Setup environment and database (now we're in the project directory)
    setup_environment
    setup_database
    
    # Start application
    start_application
}

# Execute main function
main "$@"
