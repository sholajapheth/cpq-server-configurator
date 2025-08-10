"""
Quote service for CPQ Server Configurator.

This service handles quote creation, storage, and retrieval.
Uses in-memory storage as specified in requirements.
"""

import structlog
import uuid
from typing import Dict, List, Optional, Any
from datetime import datetime, timezone

from app.models.configuration import QuoteRequest, QuoteResponse

logger = structlog.get_logger()


class QuoteService:
    """Service for managing quote requests and responses."""

    def __init__(self):
        """Initialize the quote service with in-memory storage."""
        self._quotes: Dict[str, QuoteResponse] = {}
        logger.info("Quote service initialized with in-memory storage")

    def create_quote(self, quote_request: QuoteRequest, total_price: float) -> str:
        """
        Create a new quote and store it in memory.

        Args:
            quote_request: The quote request containing configuration and contact details
            total_price: The calculated total price for the configuration

        Returns:
            str: The unique quote ID
        """
        # Generate unique quote ID
        quote_id = f"quote_{uuid.uuid4().hex[:8]}"

        # Create quote response
        quote_response = QuoteResponse(
            quote_id=quote_id,
            configuration=quote_request.configuration,
            total_price=total_price,
            contact=quote_request.contact,
            created_at=datetime.now(timezone.utc),
        )

        # Store in memory
        self._quotes[quote_id] = quote_response

        logger.info(
            "Quote created successfully",
            quote_id=quote_id,
            customer_email=quote_request.contact.email,
            total_price=total_price,
        )

        return quote_id

    def get_quote(self, quote_id: str) -> Optional[QuoteResponse]:
        """
        Retrieve a quote by ID.

        Args:
            quote_id: The unique identifier of the quote

        Returns:
            Optional[QuoteResponse]: The quote if found, None otherwise
        """
        quote = self._quotes.get(quote_id)

        if quote:
            logger.info("Quote retrieved successfully", quote_id=quote_id)
        else:
            logger.warning("Quote not found", quote_id=quote_id)

        return quote

    def get_all_quotes(self) -> List[QuoteResponse]:
        """
        Get all stored quotes.

        Returns:
            List[QuoteResponse]: All stored quotes
        """
        quotes = list(self._quotes.values())

        # Sort by creation date (newest first)
        quotes.sort(key=lambda x: x.created_at, reverse=True)

        logger.info("All quotes retrieved", count=len(quotes))
        return quotes

    def delete_quote(self, quote_id: str) -> bool:
        """
        Delete a quote by ID.

        Args:
            quote_id: The unique identifier of the quote

        Returns:
            bool: True if quote was deleted, False if not found
        """
        if quote_id in self._quotes:
            del self._quotes[quote_id]
            logger.info("Quote deleted successfully", quote_id=quote_id)
            return True
        else:
            logger.warning("Quote not found for deletion", quote_id=quote_id)
            return False

    def get_quotes_by_customer(self, email: str) -> List[QuoteResponse]:
        """
        Get all quotes for a specific customer.

        Args:
            email: The customer's email address

        Returns:
            List[QuoteResponse]: All quotes for the customer
        """
        customer_quotes = [
            quote
            for quote in self._quotes.values()
            if quote.contact.email.lower() == email.lower()
        ]

        # Sort by creation date (newest first)
        customer_quotes.sort(key=lambda x: x.created_at, reverse=True)

        logger.info(
            "Customer quotes retrieved",
            customer_email=email,
            count=len(customer_quotes),
        )

        return customer_quotes

    def get_quotes_by_date_range(
        self, start_date: datetime, end_date: datetime
    ) -> List[QuoteResponse]:
        """
        Get all quotes created within a date range.

        Args:
            start_date: Start of the date range (inclusive)
            end_date: End of the date range (inclusive)

        Returns:
            List[QuoteResponse]: All quotes within the date range
        """
        date_range_quotes = [
            quote
            for quote in self._quotes.values()
            if start_date <= quote.created_at <= end_date
        ]

        # Sort by creation date (newest first)
        date_range_quotes.sort(key=lambda x: x.created_at, reverse=True)

        logger.info(
            "Date range quotes retrieved",
            start_date=start_date.isoformat(),
            end_date=end_date.isoformat(),
            count=len(date_range_quotes),
        )

        return date_range_quotes

    def get_quotes_by_price_range(
        self, min_price: float, max_price: float
    ) -> List[QuoteResponse]:
        """
        Get all quotes within a price range.

        Args:
            min_price: Minimum price (inclusive)
            max_price: Maximum price (inclusive)

        Returns:
            List[QuoteResponse]: All quotes within the price range
        """
        price_range_quotes = [
            quote
            for quote in self._quotes.values()
            if min_price <= quote.total_price <= max_price
        ]

        # Sort by creation date (newest first)
        price_range_quotes.sort(key=lambda x: x.created_at, reverse=True)

        logger.info(
            "Price range quotes retrieved",
            min_price=min_price,
            max_price=max_price,
            count=len(price_range_quotes),
        )

        return price_range_quotes

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about stored quotes.

        Returns:
            Dict[str, Any]: Statistics about quotes
        """
        if not self._quotes:
            return {
                "total_quotes": 0,
                "average_price": 0.0,
                "min_price": 0.0,
                "max_price": 0.0,
                "total_revenue": 0.0,
            }

        prices = [quote.total_price for quote in self._quotes.values()]
        total_revenue = sum(prices)

        stats = {
            "total_quotes": len(self._quotes),
            "average_price": total_revenue / len(self._quotes),
            "min_price": min(prices),
            "max_price": max(prices),
            "total_revenue": total_revenue,
        }

        logger.info("Quote statistics calculated", stats=stats)
        return stats

    def clear_all_quotes(self) -> int:
        """
        Clear all stored quotes.

        Returns:
            int: Number of quotes that were cleared
        """
        count = len(self._quotes)
        self._quotes.clear()

        logger.info("All quotes cleared", count=count)
        return count
