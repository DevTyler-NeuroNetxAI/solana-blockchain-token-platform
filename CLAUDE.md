# Solana Blockchain Token Platform - Claude AI Assistant Guide

This file contains context and instructions for Claude Code to assist with this project.

## Project Overview

**Project**: Solana Blockchain Token Platform
**Description**: Solana Blockchain Token Platform is a comprehensive solution that a solana blockchain token sniper with all features. Built with modern technology stack and designed for scalability, security, and user experience.
**Technology Stack**: Python + FastAPI + SQLAlchemy
**Complexity**: simple

## Architecture

This is a Python + FastAPI + SQLAlchemy application with the following key components:

### Features
- **User Authentication** (high priority): Secure user registration and login system
- **API Documentation** (medium priority): Comprehensive API documentation
- **Error Handling** (high priority): Robust error handling and logging

### Technology Stack
- Node.js 20.x (backend): Modern JavaScript runtime
- TypeScript 5.x (backend): Type safety and enhanced developer experience
- Python 3.11 (ai-ml): AI/ML model development
- TensorFlow 2.15 (ai-ml): Machine learning framework
- PostgreSQL 16 (database): Robust relational database

## Development Guidelines

### Code Style
- Follow PEP 8 style guidelines
- Use type hints for all function parameters and return values
- Use docstrings for all public functions and classes
- Line length: 100 characters maximum
- Use black for code formatting
- Use isort for import sorting

### Testing Strategy
- Use pytest for testing framework
- Aim for 80%+ code coverage
- Write unit tests for all business logic
- Use FastAPI TestClient for API testing
- Mock external dependencies in tests

### Common Tasks

When working on this project, you should:

1. **Running the Application**:
   ```bash
   # Install dependencies
pip install -r requirements.txt

# Run database migrations
alembic upgrade head

# Start the application
python main.py
   ```

2. **Running Tests**:
   ```bash
   # Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test
pytest tests/test_feature.py::test_function
   ```

3. **Database Operations**:
   ```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

4. **Adding New Features**:
   - Create feature branch
   - Implement feature following existing patterns
   - Add comprehensive tests
   - Update documentation
   - Submit pull request

### File Structure
```
app/
├── api/          # API endpoints
├── core/         # Core configuration
├── models/       # Database models
├── schemas/      # Pydantic schemas
├── services/     # Business logic
└── tests/        # Test files
```

### Configuration
- Environment variables are defined in `.env` (copy from `.env.template`)
- Application configuration is centralized in the config module
- Database settings, API keys, and service URLs are environment-based

### Security Considerations
- All user inputs are validated and sanitized
- Authentication and authorization are implemented
- Environment variables are used for sensitive data
- HTTPS is enforced in production

## AI Assistant Instructions

When asked to help with this project:

1. **Always maintain consistency** with the existing codebase patterns
2. **Follow the established architecture** and don't introduce conflicting patterns
3. **Include comprehensive tests** for any new code
4. **Update documentation** when making significant changes
5. **Consider security implications** of any modifications
6. **Validate environment setup** before making changes

### Useful Commands for Development

```bash
# Development workflow
# Format code
black .
isort .

# Type checking
mypy app/

# Linting
flake8 app/

# Run tests
pytest --cov=app
```

## Project-Specific Notes

### Business Logic
Solana Blockchain Token Platform is a comprehensive solution that a solana blockchain token sniper with all features. Built with modern technology stack and designed for scalability, security, and user experience.

### Key Features
- User Authentication: Secure user registration and login system
- API Documentation: Comprehensive API documentation
- Error Handling: Robust error handling and logging

### Target Audience
general users, businesses, organizations

### Estimated Timeline
23 weeks to market

### Innovation Score
10/10

---

*This file was auto-generated. Update it as the project evolves.*
