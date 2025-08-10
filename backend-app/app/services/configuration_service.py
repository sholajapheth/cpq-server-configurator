"""
Configuration service for CPQ Server Configurator.

This service handles all business logic related to server configuration,
including pricing calculation, dependency validation, and dynamic pricing rules.
"""

import structlog
from typing import Dict, List, Optional


from app.models.configuration import (
    ConfigurationOptions,
    ConfigurationOption,
    DependencyRule,
    DynamicPricingRule,
    ServerConfiguration,
    OptionType,
)

logger = structlog.get_logger()


class ConfigurationService:
    """Service for managing server configuration options and business rules."""

    def __init__(self):
        """Initialize the configuration service."""
        self._configuration_options: Optional[ConfigurationOptions] = None
        self._options_by_type: Dict[str, List[ConfigurationOption]] = {}
        self._options_by_id: Dict[str, ConfigurationOption] = {}

    def initialize_configuration(self) -> None:
        """Initialize the configuration with all available options and business rules."""
        logger.info("Initializing configuration options")

        # Define all configuration options
        options = [
            # CPU Architecture options
            ConfigurationOption(
                id="amd_ryzen_9",
                name="AMD Ryzen 9",
                value="amd_ryzen_9",
                type=OptionType.CPU_ARCHITECTURE,
                price=0.0,
                description="High-performance AMD processor",
            ),
            ConfigurationOption(
                id="arm64",
                name="ARM64",
                value="arm64",
                type=OptionType.CPU_ARCHITECTURE,
                price=0.0,
                description="ARM64 architecture for energy efficiency",
            ),
            ConfigurationOption(
                id="intel_xeon_silver",
                name="Intel Xeon Silver",
                value="intel_xeon_silver",
                type=OptionType.CPU_ARCHITECTURE,
                price=49.0,
                description="Enterprise-grade Intel processor",
            ),
            # CPU Cores options
            ConfigurationOption(
                id="cores_4",
                name="4 Cores",
                value="4",
                type=OptionType.CPU_CORES,
                price=0.0,
                description="4 CPU cores",
            ),
            ConfigurationOption(
                id="cores_8",
                name="8 Cores",
                value="8",
                type=OptionType.CPU_CORES,
                price=80.0,
                description="8 CPU cores",
            ),
            ConfigurationOption(
                id="cores_16",
                name="16 Cores",
                value="16",
                type=OptionType.CPU_CORES,
                price=160.0,
                description="16 CPU cores",
            ),
            # RAM options
            ConfigurationOption(
                id="ram_16gb",
                name="16 GB",
                value="16_gb",
                type=OptionType.RAM,
                price=0.0,
                description="16 GB RAM",
            ),
            ConfigurationOption(
                id="ram_32gb",
                name="32 GB",
                value="32_gb",
                type=OptionType.RAM,
                price=29.0,
                description="32 GB RAM",
            ),
            ConfigurationOption(
                id="ram_64gb",
                name="64 GB",
                value="64_gb",
                type=OptionType.RAM,
                price=99.0,
                description="64 GB RAM",
            ),
            # Storage options
            ConfigurationOption(
                id="storage_480gb_nvme",
                name="480 GB NVMe",
                value="480_gb_nvme",
                type=OptionType.STORAGE,
                price=0.0,
                description="480 GB NVMe SSD",
            ),
            ConfigurationOption(
                id="storage_1tb_ssd",
                name="1TB SSD",
                value="1tb_ssd",
                type=OptionType.STORAGE,
                price=20.0,
                description="1TB SSD storage",
            ),
            ConfigurationOption(
                id="storage_2tb_hdd",
                name="2TB HDD",
                value="2tb_hdd",
                type=OptionType.STORAGE,
                price=15.0,
                description="2TB HDD storage",
            ),
            # OS options
            ConfigurationOption(
                id="os_ubuntu",
                name="Ubuntu",
                value="ubuntu",
                type=OptionType.OS,
                price=0.0,
                description="Ubuntu Linux",
            ),
            ConfigurationOption(
                id="os_windows_11",
                name="Windows 11",
                value="windows_11",
                type=OptionType.OS,
                price=29.0,
                description="Windows 11",
            ),
            ConfigurationOption(
                id="os_windows_server_2022",
                name="Windows Server 2022",
                value="windows_server_2022",
                type=OptionType.OS,
                price=99.0,
                description="Windows Server 2022",
            ),
        ]

        # Define dependency rules
        dependencies = [
            DependencyRule(
                id="windows_arm64_incompatibility",
                name="Windows OS not available on ARM64",
                description="Windows operating systems are not available when ARM64 CPU is selected",
                condition={"option_type": "cpu_architecture", "value": "arm64"},
                affected_option_type=OptionType.OS,
                affected_values=["windows_11", "windows_server_2022"],
                action="disable",
            )
        ]

        # Define dynamic pricing rules
        dynamic_pricing = [
            DynamicPricingRule(
                id="arm64_ram_discount",
                name="ARM64 RAM Discount",
                description="RAM is 20% cheaper when ARM64 CPU is selected",
                condition={"option_type": "cpu_architecture", "value": "arm64"},
                affected_option_type=OptionType.RAM,
                discount_percentage=20.0,
            )
        ]

        # Create configuration options object
        self._configuration_options = ConfigurationOptions(
            base_price=50.0,
            options=options,
            dependencies=dependencies,
            dynamic_pricing=dynamic_pricing,
        )

        # Build lookup dictionaries for efficient access
        self._build_lookup_dictionaries()

        logger.info(
            "Configuration options initialized successfully",
            options_count=len(options),
            dependencies_count=len(dependencies),
            dynamic_pricing_count=len(dynamic_pricing),
        )

    def _build_lookup_dictionaries(self) -> None:
        """Build lookup dictionaries for efficient option access."""
        self._options_by_type = {}
        self._options_by_id = {}

        for option in self._configuration_options.options:
            # Group by type
            if option.type not in self._options_by_type:
                self._options_by_type[option.type] = []
            self._options_by_type[option.type].append(option)

            # Index by ID
            self._options_by_id[option.id] = option

    def get_configuration_options(self) -> ConfigurationOptions:
        """Get all configuration options and business rules."""
        if not self._configuration_options:
            raise RuntimeError("Configuration not initialized")
        return self._configuration_options

    def validate_configuration(self, configuration: ServerConfiguration) -> bool:
        """
        Validate a server configuration against business rules.

        Args:
            configuration: The server configuration to validate

        Returns:
            bool: True if configuration is valid, False otherwise
        """
        logger.info(
            "Validating configuration",
            cpu_architecture=configuration.cpu_architecture,
            cpu_cores=configuration.cpu_cores,
            ram=configuration.ram,
            storage=configuration.storage,
            os=configuration.os,
        )

        # Check dependency rules
        for dependency in self._configuration_options.dependencies:
            if self._is_dependency_triggered(configuration, dependency):
                if not self._is_dependency_satisfied(configuration, dependency):
                    logger.warning(
                        "Configuration violates dependency rule",
                        rule_id=dependency.id,
                        rule_name=dependency.name,
                    )
                    return False

        logger.info("Configuration validation successful")
        return True

    def _is_dependency_triggered(
        self, configuration: ServerConfiguration, dependency: DependencyRule
    ) -> bool:
        """Check if a dependency rule is triggered by the configuration."""
        condition = dependency.condition
        option_type = condition.get("option_type")
        expected_value = condition.get("value")

        # Get the actual value from configuration
        actual_value = getattr(configuration, option_type, None)

        return actual_value == expected_value

    def _is_dependency_satisfied(
        self, configuration: ServerConfiguration, dependency: DependencyRule
    ) -> bool:
        """Check if a dependency rule is satisfied by the configuration."""
        option_type = dependency.affected_option_type
        affected_values = dependency.affected_values

        # Get the actual value from configuration
        actual_value = getattr(configuration, option_type, None)

        # If the actual value is in the affected values, the dependency is NOT satisfied
        return actual_value not in affected_values

    def calculate_price(self, configuration: ServerConfiguration) -> float:
        """
        Calculate the total price for a server configuration.

        Args:
            configuration: The server configuration

        Returns:
            float: The total calculated price
        """
        logger.info(
            "Calculating price for configuration",
            cpu_architecture=configuration.cpu_architecture,
            cpu_cores=configuration.cpu_cores,
            ram=configuration.ram,
            storage=configuration.storage,
            os=configuration.os,
        )

        # Start with base price
        total_price = self._configuration_options.base_price

        # Add prices for selected options
        option_prices = {
            "cpu_architecture": configuration.cpu_architecture,
            "cpu_cores": configuration.cpu_cores,
            "ram": configuration.ram,
            "storage": configuration.storage,
            "os": configuration.os,
        }

        for option_type, option_value in option_prices.items():
            option = self._get_option_by_value(option_type, option_value)
            if option:
                base_price = option.price

                # Apply dynamic pricing rules
                discounted_price = self._apply_dynamic_pricing(
                    configuration, option_type, option_value, base_price
                )

                total_price += discounted_price

                logger.debug(
                    "Option price calculated",
                    option_type=option_type,
                    option_value=option_value,
                    base_price=base_price,
                    final_price=discounted_price,
                )

        logger.info("Price calculation completed", total_price=total_price)
        return total_price

    def _get_option_by_value(
        self, option_type: str, option_value: str
    ) -> Optional[ConfigurationOption]:
        """Get a configuration option by its type and value."""
        for option in self._configuration_options.options:
            if option.type == option_type and option.value == option_value:
                return option
        return None

    def _apply_dynamic_pricing(
        self,
        configuration: ServerConfiguration,
        option_type: str,
        option_value: str,
        base_price: float,
    ) -> float:
        """
        Apply dynamic pricing rules to an option.

        Args:
            configuration: The server configuration
            option_type: The type of the option
            option_value: The value of the option
            base_price: The base price of the option

        Returns:
            float: The price after applying dynamic pricing rules
        """
        final_price = base_price

        for rule in self._configuration_options.dynamic_pricing:
            # Check if this rule affects the current option type
            if rule.affected_option_type != option_type:
                continue

            # Check if the rule is triggered by the current configuration
            if self._is_dynamic_pricing_triggered(configuration, rule):
                # Apply discount
                discount = base_price * (rule.discount_percentage / 100.0)
                final_price = base_price - discount

                logger.debug(
                    "Dynamic pricing applied",
                    rule_id=rule.id,
                    rule_name=rule.name,
                    base_price=base_price,
                    discount=discount,
                    final_price=final_price,
                )
                break

        return final_price

    def _is_dynamic_pricing_triggered(
        self, configuration: ServerConfiguration, rule: DynamicPricingRule
    ) -> bool:
        """Check if a dynamic pricing rule is triggered by the configuration."""
        condition = rule.condition
        option_type = condition.get("option_type")
        expected_value = condition.get("value")

        # Get the actual value from configuration
        actual_value = getattr(configuration, option_type, None)

        return actual_value == expected_value

    def get_available_options(
        self, configuration: ServerConfiguration
    ) -> Dict[str, List[ConfigurationOption]]:
        """
        Get available options for a given configuration, considering dependencies.

        Args:
            configuration: The current server configuration

        Returns:
            Dict[str, List[ConfigurationOption]]: Available options by type
        """
        available_options = {}

        for option_type, options in self._options_by_type.items():
            available_options[option_type] = []

            for option in options:
                # Check if this option is disabled by any dependency rules
                is_disabled = False

                for dependency in self._configuration_options.dependencies:
                    if (
                        dependency.affected_option_type == option_type
                        and option.value in dependency.affected_values
                    ):

                        if self._is_dependency_triggered(configuration, dependency):
                            is_disabled = True
                            break

                if not is_disabled:
                    available_options[option_type].append(option)

        return available_options
