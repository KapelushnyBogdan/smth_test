"""
Environment configuration
Developer: Set ENVIRONMENT in .env to 'stage' or 'prod'

This module loads .env variables once and caches them for the application lifecycle.
"""
import os
from typing import Optional
from dotenv import load_dotenv


class EnvironmentConfig:
    """
    Singleton class for environment configuration
    Loads .env file once and caches all variables
    """
    _instance: Optional['EnvironmentConfig'] = None
    _initialized: bool = False

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not self._initialized:
            # Load .env file once
            load_dotenv()
            self._load_variables()
            self.__class__._initialized = True

    def _load_variables(self):
        """Load and cache environment variables"""
        # Environment type
        self.environment = os.getenv('ENVIRONMENT', 'stage')

        # Database
        self.db_host = os.getenv('DB_HOST', '')
        self.db_port = int(os.getenv('DB_PORT', '5432'))
        self.db_name = os.getenv('DB_NAME', '')
        self.db_user = os.getenv('DB_USER', '')
        self.db_password = os.getenv('DB_PASSWORD', '')

        # API - Stage
        self.api_stage_base_url = os.getenv('API_STAGE_BASE_URL', '')
        self.api_stage_key = os.getenv('API_STAGE_KEY', '')

        # API - Prod
        self.api_prod_base_url = os.getenv('API_PROD_BASE_URL', '')
        self.api_prod_key = os.getenv('API_PROD_KEY', '')

        # API - Common
        self.api_timeout = int(os.getenv('API_TIMEOUT', '30'))

        # AI
        self.anthropic_api_key = os.getenv('ANTHROPIC_API_KEY', '')

    def get_environment(self) -> str:
        """Returns current environment"""
        return self.environment

    def is_stage(self) -> bool:
        """Check if running on stage"""
        return self.environment == 'stage'

    def is_prod(self) -> bool:
        """Check if running on prod"""
        return self.environment == 'prod'

    def reload(self):
        """
        Reload environment variables from .env file
        Use only if .env file changed during runtime
        """
        load_dotenv(override=True)
        self._load_variables()

    def get(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """
        Get environment variable by key
        Args:
            key: Variable name
            default: Default value if not found
        Returns:
            Variable value or default
        """
        return os.getenv(key, default)


# Global instance
_env_config = EnvironmentConfig()


# Convenience functions for backward compatibility
def get_environment() -> str:
    """Returns current environment"""
    return _env_config.get_environment()


def is_stage() -> bool:
    """Check if running on stage"""
    return _env_config.is_stage()


def is_prod() -> bool:
    """Check if running on prod"""
    return _env_config.is_prod()


def get_env_config() -> EnvironmentConfig:
    """Returns global environment config instance"""
    return _env_config


def reload_env():
    """Reload environment variables from .env file"""
    _env_config.reload()

# ---
# Update log:
# - 2026-02-26 22:18
