"""
Services Configuration
Developer: Configure connections to other external services if needed

Note: API authentication is handled in api_config.py
This file is for additional external services (if any in future)
"""
from typing import Optional, Dict
from config.environment import get_env_config


class ServiceConfig:
    """
    External services configuration
    Currently empty - add services as needed
    """
    _instance: Optional['ServiceConfig'] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # Get environment config
        self.env = get_env_config()

        # Developer: Add external services here as needed
        # Example:
        # self.services = {
        #     'external_service_name': {
        #         'url': 'https://service.com',
        #         'api_key': 'key',
        #     }
        # }
        self.services = {}

    def get_service(self, service_name: str) -> Dict:
        """
        Get service configuration
        Args:
            service_name: Name of the service
        Returns:
            Service configuration dict
        """
        return self.services.get(service_name, {})

    def add_service(self, service_name: str, config: Dict):
        """
        Add service configuration
        Args:
            service_name: Name of the service
            config: Service configuration dict
        """
        self.services[service_name] = config


# Global instance
_service_config = ServiceConfig()


# Convenience functions
def get_service_config(service_name: str = None) -> ServiceConfig:
    """
    Returns service config instance or specific service
    Args:
        service_name: Optional service name to get specific config
    Returns:
        ServiceConfig instance or specific service config
    """
    if service_name:
        return _service_config.get_service(service_name)
    return _service_config

# ---
# Update log:
# - 2026-02-26 22:18
