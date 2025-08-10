# CPQ Server Configurator - Backend

A FastAPI-based backend for configuring and quoting data center server rentals. This application implements a complete CPQ (Configure, Price, Quote) system with dynamic pricing rules and dependency management.

## Features

- **Server Configuration Options**: CPU architecture, cores, RAM, storage, and operating system selection
- **Dynamic Pricing**: Real-time price calculation with business rules (e.g., ARM64 RAM discount)
- **Dependency Management**: Enforce compatibility rules (e.g., Windows not available on ARM64)
- **Quote Management**: Create, store, and retrieve quote requests with customer information
- **RESTful API**: Clean, well-documented API endpoints with automatic OpenAPI documentation
- **Comprehensive Testing**: Unit tests and API tests for all functionality
- **Development Tools**: Makefile with common development commands

## Business Logic

### Configuration Options & Pricing

| Component | Options | Base Price | Additional Cost |
|-----------|---------|------------|-----------------|
| **Base Server** | - | €50 | - |
| **CPU Architecture** | AMD Ryzen 9, ARM64, Intel Xeon Silver | €0, €0, €49 | - |
| **CPU Cores** | 4, 8, 16 cores | €0, €80, €160 | - |
| **RAM** | 16 GB, 32 GB, 64 GB | €0, €29, €99 | - |
| **Storage** | 480 GB NVMe, 1TB SSD, 2TB HDD | €0, €20, €15 | - |
| **OS** | Ubuntu, Windows 11, Windows Server 2022 | €0, €29, €99 | - |

### Business Rules

1. **Dependency Rule**: Windows operating systems are not available when ARM64 CPU is selected
2. **Dynamic Pricing Rule**: RAM is 20% cheaper when ARM64 CPU is selected

## API Endpoints

### Configuration Options
- `GET /api/configuration` - Get all available configuration options, dependencies, and pricing rules

### Quote Management
- `POST /api/quote` - Create a new quote request
- `GET /api/quote/{quote_id}` - Get a specific quote by ID
- `GET /api/quotes` - Get all stored quotes

### System
- `GET /` - API information
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

## Quick Start

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cpq-server-configurator/backend-app
   ```

2. **Install dependencies**
   ```bash
   make install
   # or
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   make dev
   # or
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. **Access the application**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

## Development Commands

The project includes a comprehensive Makefile with common development commands:

```bash
# Install dependencies
make install

# Run in development mode (with auto-reload)
make dev

# Run in production mode
make run

# Run tests
make test

# Run linting checks
make lint

# Format code
make format

# Clean up cache files
make clean

# Build Docker image
make docker-build

# Run with Docker
make docker-run
```

## Testing

### Run all tests
```bash
make test
```

### Run specific test files
```bash
pytest tests/test_configuration_service.py -v
pytest tests/test_quote_service.py -v
pytest tests/test_api.py -v
```

### Run with coverage
```bash
pytest tests/ --cov=app --cov-report=html
```

## API Examples

### Get Configuration Options
```bash
curl http://localhost:8000/api/configuration
```

### Create a Quote
```bash
curl -X POST http://localhost:8000/api/quote \
  -H "Content-Type: application/json" \
  -d '{
    "configuration": {
      "cpu_architecture": "amd_ryzen_9",
      "cpu_cores": "8",
      "ram": "32_gb",
      "storage": "1tb_ssd",
      "os": "ubuntu"
    },
    "contact": {
      "name": "John Doe",
      "email": "john.doe@example.com",
      "company": "Tech Corp",
      "phone": "+1-555-0123",
      "message": "Interested in server configuration for our development team."
    }
  }'
```

### Get a Quote
```bash
curl http://localhost:8000/api/quote/{quote_id}
```

## Project Structure

```
backend-app/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── models/
│   │   ├── __init__.py
│   │   └── configuration.py    # Pydantic models
│   └── services/
│       ├── __init__.py
│       ├── configuration_service.py  # Business logic
│       └── quote_service.py         # Quote management
├── tests/
│   ├── __init__.py
│   ├── test_configuration_service.py
│   ├── test_quote_service.py
│   └── test_api.py
├── requirements.txt
├── Makefile
└── README.md
```

## Architecture

### Design Principles

1. **Separation of Concerns**: Business logic separated from API layer
2. **Data Validation**: Comprehensive Pydantic models for request/response validation
3. **Error Handling**: Proper HTTP status codes and error messages
4. **Logging**: Structured logging with context information
5. **Testing**: Comprehensive test coverage for all components

### Key Components

- **FastAPI Application**: Main application with CORS support and middleware
- **Configuration Service**: Manages all business logic for pricing and dependencies
- **Quote Service**: Handles quote creation and storage (in-memory)
- **Pydantic Models**: Data validation and serialization
- **Structured Logging**: Comprehensive logging with structlog

## Business Logic Implementation

### Price Calculation
The system calculates prices dynamically based on:
1. Base server price (€50)
2. Selected configuration options
3. Dynamic pricing rules (e.g., ARM64 RAM discount)

### Dependency Validation
The system enforces business rules such as:
- Windows OS not available on ARM64 CPU
- All other combinations are valid

### Dynamic Pricing
Special pricing rules are applied:
- RAM is 20% cheaper when ARM64 CPU is selected

## Assumptions and Design Decisions

1. **In-Memory Storage**: Quotes are stored in memory as specified in requirements
2. **No Authentication**: No authentication system as per requirements
3. **CORS Support**: Enabled for frontend integration
4. **Structured Logging**: Using structlog for better observability
5. **Comprehensive Testing**: Unit tests for all business logic and API endpoints
6. **OpenAPI Documentation**: Automatic API documentation generation
7. **Error Handling**: Proper HTTP status codes and validation errors

## Future Enhancements

1. **Database Integration**: Replace in-memory storage with persistent database
2. **Authentication**: Add user authentication and authorization
3. **Rate Limiting**: Implement API rate limiting
4. **Caching**: Add Redis caching for configuration options
5. **Monitoring**: Add metrics and monitoring
6. **Docker**: Containerization for deployment
7. **CI/CD**: Automated testing and deployment pipeline

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License. 