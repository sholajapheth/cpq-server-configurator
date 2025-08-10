# CPQ Server Configurator

A comprehensive server configuration tool with a FastAPI backend and Next.js frontend for managing and configuring server setups.

## Project Structure

```
cpq-server-configurator/
├── backend-app/          # FastAPI backend application
│   ├── app/             # Main application code
│   ├── models/          # Data models
│   ├── services/        # Business logic services
│   └── requirements.txt # Python dependencies
└── frontend-app/        # Next.js frontend application
    ├── src/             # Source code
    ├── components/      # React components
    ├── pages/          # Next.js pages
    └── package.json    # Node.js dependencies
```

## Features

- **Backend**: FastAPI-based REST API with configuration management
- **Frontend**: Modern Next.js application with TypeScript
- **Configuration Management**: Server configuration templates and management
- **Quote Generation**: Automated quote generation for server configurations
- **Modern UI**: Responsive and accessible user interface

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- Poetry (for Python dependency management)
- npm or yarn (for Node.js dependency management)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend-app
   ```

2. Install Python dependencies:
   ```bash
   poetry install
   ```

3. Activate the virtual environment:
   ```bash
   poetry shell
   ```

4. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend-app
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   # or
   yarn install
   ```

3. Run the development server:
   ```bash
   npm run dev
   # or
   yarn dev
   ```

The frontend will be available at `http://localhost:3000`

## API Documentation

Once the backend is running, you can access:
- Interactive API docs: `http://localhost:8000/docs`
- ReDoc documentation: `http://localhost:8000/redoc`

## Development

### Backend Development

The backend uses FastAPI with:
- SQLAlchemy for database operations
- Pydantic for data validation
- Poetry for dependency management

### Frontend Development

The frontend uses Next.js with:
- TypeScript for type safety
- React hooks for state management
- Modern CSS-in-JS solutions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
