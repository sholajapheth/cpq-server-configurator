"""
Main FastAPI application for CPQ Server Configurator.

This module contains the main FastAPI application with all endpoints
for server configuration and quote management.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import structlog
from datetime import datetime, timezone
from typing import List

from app.models.configuration import (
    ConfigurationOptions,
    QuoteRequest,
    QuoteResponse,
    ServerConfiguration,
)
from app.services.configuration_service import ConfigurationService
from app.services.quote_service import QuoteService
from contextlib import asynccontextmanager

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer(),
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()

# Initialize services
config_service = ConfigurationService()
quote_service = QuoteService()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler for FastAPI."""
    logger.info("Starting CPQ Server Configurator API")
    config_service.initialize_configuration()
    yield
    logger.info("Shutting down CPQ Server Configurator API")


# Initialize FastAPI app
app = FastAPI(
    title="CPQ Server Configurator API",
    description="API for configuring and quoting data center server rentals",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "CPQ Server Configurator API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "cpq-server-configurator",
    }


@app.get("/api/configuration", response_model=ConfigurationOptions)
async def get_configuration_options():
    """
    Get all available server configuration options.

    Returns:
        ConfigurationOptions: All available options with pricing, dependencies, and dynamic pricing rules
    """
    try:
        logger.info("Fetching configuration options")
        options = config_service.get_configuration_options()
        logger.info(
            "Configuration options retrieved successfully",
            options_count=len(options.options),
        )
        return options
    except Exception as e:
        logger.error("Error fetching configuration options", error=str(e))
        raise HTTPException(
            status_code=500, detail="Failed to fetch configuration options"
        )


@app.post("/api/configuration/validate")
async def validate_configuration(configuration: ServerConfiguration):
    """
    Validate a server configuration.

    Args:
        configuration: The server configuration to validate

    Returns:
        dict: Validation result with available options
    """
    try:
        logger.info("Validating configuration")
        is_valid = config_service.validate_configuration(configuration)
        available_options = config_service.get_available_options(configuration)

        return {
            "isValid": is_valid,
            "availableOptions": available_options,
            "errors": [] if is_valid else ["Invalid configuration"],
        }
    except Exception as e:
        logger.error("Error validating configuration", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to validate configuration")


@app.post("/api/configuration/price")
async def calculate_price(configuration: ServerConfiguration):
    """
    Calculate price for a server configuration.

    Args:
        configuration: The server configuration to price

    Returns:
        dict: The calculated price
    """
    try:
        logger.info("Calculating configuration price")
        total_price = config_service.calculate_price(configuration)

        return {"totalPrice": total_price}
    except Exception as e:
        logger.error("Error calculating price", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to calculate price")


@app.post("/api/quote", response_model=QuoteResponse)
async def create_quote(quote_request: QuoteRequest):
    """
    Create a new quote request.

    Args:
        quote_request: The quote request containing configuration and contact details

    Returns:
        QuoteResponse: The created quote with ID and calculated price
    """
    try:
        logger.info(
            "Creating new quote request", customer_email=quote_request.contact.email
        )

        # Validate configuration
        if not config_service.validate_configuration(quote_request.configuration):
            raise HTTPException(status_code=400, detail="Invalid configuration")

        # Calculate price
        total_price = config_service.calculate_price(quote_request.configuration)

        # Store quote
        quote_id = quote_service.create_quote(quote_request, total_price)

        logger.info(
            "Quote created successfully", quote_id=quote_id, total_price=total_price
        )

        return QuoteResponse(
            quote_id=quote_id,
            configuration=quote_request.configuration,
            total_price=total_price,
            contact=quote_request.contact,
            created_at=datetime.now(timezone.utc),
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating quote", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to create quote")


@app.get("/api/quote/{quote_id}", response_model=QuoteResponse)
async def get_quote(quote_id: str):
    """
    Get a specific quote by ID.

    Args:
        quote_id: The unique identifier of the quote

    Returns:
        QuoteResponse: The quote details
    """
    try:
        logger.info("Fetching quote", quote_id=quote_id)
        quote = quote_service.get_quote(quote_id)

        if not quote:
            raise HTTPException(status_code=404, detail="Quote not found")

        logger.info("Quote retrieved successfully", quote_id=quote_id)
        return quote
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error fetching quote", quote_id=quote_id, error=str(e))
        raise HTTPException(status_code=500, detail="Failed to fetch quote")


@app.get("/api/quotes", response_model=List[QuoteResponse])
async def get_all_quotes():
    """
    Get all stored quotes.

    Returns:
        List[QuoteResponse]: All stored quotes
    """
    try:
        logger.info("Fetching all quotes")
        quotes = quote_service.get_all_quotes()
        logger.info("All quotes retrieved successfully", count=len(quotes))
        return quotes
    except Exception as e:
        logger.error("Error fetching all quotes", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to fetch quotes")


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler for unhandled exceptions."""
    logger.error("Unhandled exception", error=str(exc), path=request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
