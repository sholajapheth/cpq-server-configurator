"""
Configuration models for CPQ Server Configurator.

This module contains all Pydantic models for server configuration,
pricing, dependencies, and quote management.
"""

from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict
from typing import List, Dict, Any, Optional
from enum import Enum
from datetime import datetime


class OptionType(str, Enum):
    """Enumeration of configuration option types."""

    CPU_ARCHITECTURE = "cpu_architecture"
    CPU_CORES = "cpu_cores"
    RAM = "ram"
    STORAGE = "storage"
    OS = "os"


class CPUArchitecture(str, Enum):
    """Available CPU architecture options."""

    AMD_RYZEN_9 = "amd_ryzen_9"
    ARM64 = "arm64"
    INTEL_XEON_SILVER = "intel_xeon_silver"


class CPUCores(str, Enum):
    """Available CPU core options."""

    CORES_4 = "4"
    CORES_8 = "8"
    CORES_16 = "16"


class RAM(str, Enum):
    """Available RAM options."""

    RAM_16GB = "16_gb"
    RAM_32GB = "32_gb"
    RAM_64GB = "64_gb"


class Storage(str, Enum):
    """Available storage options."""

    NVME_480GB = "480_gb_nvme"
    SSD_1TB = "1tb_ssd"
    HDD_2TB = "2tb_hdd"


class OS(str, Enum):
    """Available operating system options."""

    UBUNTU = "ubuntu"
    WINDOWS_11 = "windows_11"
    WINDOWS_SERVER_2022 = "windows_server_2022"


class ConfigurationOption(BaseModel):
    """Model for a single configuration option."""

    id: str = Field(..., description="Unique identifier for the option")
    name: str = Field(..., description="Human-readable name")
    value: str = Field(..., description="Option value")
    type: OptionType = Field(..., description="Type of configuration option")
    price: float = Field(..., description="Additional price for this option")
    description: Optional[str] = Field(None, description="Optional description")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "amd_ryzen_9",
                "name": "AMD Ryzen 9",
                "value": "amd_ryzen_9",
                "type": "cpu_architecture",
                "price": 0.0,
                "description": "High-performance AMD processor",
            }
        }
    )


class DependencyRule(BaseModel):
    """Model for dependency rules between configuration options."""

    id: str = Field(..., description="Unique identifier for the rule")
    name: str = Field(..., description="Human-readable rule name")
    description: str = Field(..., description="Description of the dependency rule")
    condition: Dict[str, Any] = Field(
        ..., description="Condition that triggers the rule"
    )
    affected_option_type: OptionType = Field(
        ..., description="Type of option affected by this rule"
    )
    affected_values: List[str] = Field(
        ..., description="Values that are affected by this rule"
    )
    action: str = Field(..., description="Action to take (e.g., 'disable', 'hide')")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "windows_arm64_incompatibility",
                "name": "Windows OS not available on ARM64",
                "description": "Windows operating systems are not available when ARM64 CPU is selected",
                "condition": {"option_type": "cpu_architecture", "value": "arm64"},
                "affected_option_type": "os",
                "affected_values": ["windows_11", "windows_server_2022"],
                "action": "disable",
            }
        }
    )


class DynamicPricingRule(BaseModel):
    """Model for dynamic pricing rules."""

    id: str = Field(..., description="Unique identifier for the rule")
    name: str = Field(..., description="Human-readable rule name")
    description: str = Field(..., description="Description of the pricing rule")
    condition: Dict[str, Any] = Field(
        ..., description="Condition that triggers the rule"
    )
    affected_option_type: OptionType = Field(
        ..., description="Type of option affected by this rule"
    )
    discount_percentage: float = Field(..., description="Discount percentage to apply")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "arm64_ram_discount",
                "name": "ARM64 RAM Discount",
                "description": "RAM is 20% cheaper when ARM64 CPU is selected",
                "condition": {"option_type": "cpu_architecture", "value": "arm64"},
                "affected_option_type": "ram",
                "discount_percentage": 20.0,
            }
        }
    )


class ConfigurationOptions(BaseModel):
    """Model containing all configuration options and business rules."""

    base_price: float = Field(..., description="Base price for server rental")
    options: List[ConfigurationOption] = Field(
        ..., description="All available configuration options"
    )
    dependencies: List[DependencyRule] = Field(
        ..., description="Dependency rules between options"
    )
    dynamic_pricing: List[DynamicPricingRule] = Field(
        ..., description="Dynamic pricing rules"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "base_price": 50.0,
                "options": [
                    {
                        "id": "amd_ryzen_9",
                        "name": "AMD Ryzen 9",
                        "value": "amd_ryzen_9",
                        "type": "cpu_architecture",
                        "price": 0.0,
                    }
                ],
                "dependencies": [
                    {
                        "id": "windows_arm64_incompatibility",
                        "name": "Windows OS not available on ARM64",
                        "description": "Windows operating systems are not available when ARM64 CPU is selected",
                        "condition": {
                            "option_type": "cpu_architecture",
                            "value": "arm64",
                        },
                        "affected_option_type": "os",
                        "affected_values": ["windows_11", "windows_server_2022"],
                        "action": "disable",
                    }
                ],
                "dynamic_pricing": [
                    {
                        "id": "arm64_ram_discount",
                        "name": "ARM64 RAM Discount",
                        "description": "RAM is 20% cheaper when ARM64 CPU is selected",
                        "condition": {
                            "option_type": "cpu_architecture",
                            "value": "arm64",
                        },
                        "affected_option_type": "ram",
                        "discount_percentage": 20.0,
                    }
                ],
            }
        }
    )


class ServerConfiguration(BaseModel):
    """Model for a server configuration selection."""

    cpu_architecture: str = Field(..., description="Selected CPU architecture")
    cpu_cores: str = Field(..., description="Selected CPU cores")
    ram: str = Field(..., description="Selected RAM")
    storage: str = Field(..., description="Selected storage")
    os: str = Field(..., description="Selected operating system")

    @field_validator("cpu_architecture")
    @classmethod
    def validate_cpu_architecture(cls, v):
        valid_values = [arch.value for arch in CPUArchitecture]
        if v not in valid_values:
            raise ValueError(
                f"Invalid CPU architecture. Must be one of: {valid_values}"
            )
        return v

    @field_validator("cpu_cores")
    @classmethod
    def validate_cpu_cores(cls, v):
        valid_values = [cores.value for cores in CPUCores]
        if v not in valid_values:
            raise ValueError(f"Invalid CPU cores. Must be one of: {valid_values}")
        return v

    @field_validator("ram")
    @classmethod
    def validate_ram(cls, v):
        valid_values = [ram.value for ram in RAM]
        if v not in valid_values:
            raise ValueError(f"Invalid RAM. Must be one of: {valid_values}")
        return v

    @field_validator("storage")
    @classmethod
    def validate_storage(cls, v):
        valid_values = [storage.value for storage in Storage]
        if v not in valid_values:
            raise ValueError(f"Invalid storage. Must be one of: {valid_values}")
        return v

    @field_validator("os")
    @classmethod
    def validate_os(cls, v):
        valid_values = [os.value for os in OS]
        if v not in valid_values:
            raise ValueError(f"Invalid OS. Must be one of: {valid_values}")
        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "cpu_architecture": "amd_ryzen_9",
                "cpu_cores": "8",
                "ram": "32_gb",
                "storage": "1tb_ssd",
                "os": "ubuntu",
            }
        }
    )


class ContactInfo(BaseModel):
    """Model for customer contact information."""

    name: str = Field(..., min_length=1, max_length=100, description="Customer name")
    email: EmailStr = Field(..., description="Customer email address")
    company: Optional[str] = Field(None, max_length=100, description="Company name")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    message: Optional[str] = Field(
        None, max_length=1000, description="Additional message"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "John Doe",
                "email": "john.doe@example.com",
                "company": "Tech Corp",
                "phone": "+1-555-0123",
                "message": "Interested in server configuration for our development team.",
            }
        }
    )


class QuoteRequest(BaseModel):
    """Model for a quote request."""

    configuration: ServerConfiguration = Field(
        ..., description="Selected server configuration"
    )
    contact: ContactInfo = Field(..., description="Customer contact information")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "configuration": {
                    "cpu_architecture": "amd_ryzen_9",
                    "cpu_cores": "8",
                    "ram": "32_gb",
                    "storage": "1tb_ssd",
                    "os": "ubuntu",
                },
                "contact": {
                    "name": "John Doe",
                    "email": "john.doe@example.com",
                    "company": "Tech Corp",
                    "phone": "+1-555-0123",
                    "message": "Interested in server configuration for our development team.",
                },
            }
        }
    )


class QuoteResponse(BaseModel):
    """Model for a quote response."""

    quote_id: str = Field(..., description="Unique quote identifier")
    configuration: ServerConfiguration = Field(
        ..., description="Selected server configuration"
    )
    total_price: float = Field(..., description="Total calculated price")
    contact: ContactInfo = Field(..., description="Customer contact information")
    created_at: datetime = Field(..., description="Quote creation timestamp")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "quote_id": "quote_123456",
                "configuration": {
                    "cpu_architecture": "amd_ryzen_9",
                    "cpu_cores": "8",
                    "ram": "32_gb",
                    "storage": "1tb_ssd",
                    "os": "ubuntu",
                },
                "total_price": 179.0,
                "contact": {
                    "name": "John Doe",
                    "email": "john.doe@example.com",
                    "company": "Tech Corp",
                    "phone": "+1-555-0123",
                    "message": "Interested in server configuration for our development team.",
                },
                "created_at": "2024-01-15T10:30:00Z",
            }
        }
    )
