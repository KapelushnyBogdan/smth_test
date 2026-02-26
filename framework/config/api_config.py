"""
API Configuration
Developer: Fill in endpoints and test connection

Usage:
    from config.api_config import get_api_config

    api = get_api_config()
    response = api.post('/endpoint', json=payload)
    # Connection is already initialized, environment-aware
"""
from typing import Optional, Dict, Any
import requests
from config.environment import get_env_config


class APIConfig:
    """
    API configuration and client manager
    Singleton pattern with environment-aware configuration
    Automatically selects stage or prod URLs based on environment
    """
    _instance: Optional['APIConfig'] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # Get environment config
        self.env = get_env_config()

        # Load stage and prod configs from environment variables
        self.stage_config = {
            'base_url': self.env.api_stage_base_url,
            'api_key': self.env.api_stage_key,
        }

        self.prod_config = {
            'base_url': self.env.api_prod_base_url,
            'api_key': self.env.api_prod_key,
        }

        # Select active config based on environment
        self.active_config = self.stage_config if self.env.is_stage() else self.prod_config

        # Common settings
        self.timeout = self.env.api_timeout
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

        # Add API key to headers if provided
        if self.active_config['api_key']:
            self.headers['Authorization'] = f"Bearer {self.active_config['api_key']}"

        # Developer: Add your endpoints here
        self.endpoints = {
            # Example: 'summon_entity': '/api/v1/entities/summon',
            # Example: 'banish_entity': '/api/v1/entities/{entity_id}/banish',
            # Example: 'check_entity': '/api/v1/entities/{entity_id}/status',
        }

        # Connection tested flag
        self._connection_tested = False

    @property
    def base_url(self) -> str:
        """Returns active base URL"""
        return self.active_config['base_url']

    @property
    def api_key(self) -> str:
        """Returns active API key"""
        return self.active_config['api_key']

    def get_endpoint(self, endpoint_name: str, **kwargs) -> str:
        """
        Get endpoint URL with optional formatting
        Args:
            endpoint_name: Name of the endpoint
            **kwargs: Values for URL formatting (e.g., entity_id='123')
        Returns:
            Full endpoint URL
        """
        endpoint = self.endpoints.get(endpoint_name, '')
        if kwargs:
            endpoint = endpoint.format(**kwargs)
        return f"{self.base_url}{endpoint}"

    def _make_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """
        Make HTTP request
        Args:
            method: HTTP method (GET, POST, PUT, DELETE, etc.)
            endpoint: Endpoint path or full URL
            **kwargs: Additional arguments for requests
        Returns:
            Response object
        """
        # If endpoint doesn't start with /, treat as full URL
        if endpoint.startswith('http'):
            url = endpoint
        else:
            url = f"{self.base_url}{endpoint}"

        kwargs.setdefault('headers', self.headers)
        kwargs.setdefault('timeout', self.timeout)

        response = requests.request(method, url, **kwargs)
        return response

    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """GET request"""
        return self._make_request('GET', endpoint, params=params)

    def post(self, endpoint: str, json: Optional[Dict] = None, data: Optional[Any] = None) -> requests.Response:
        """POST request"""
        return self._make_request('POST', endpoint, json=json, data=data)

    def put(self, endpoint: str, json: Optional[Dict] = None, data: Optional[Any] = None) -> requests.Response:
        """PUT request"""
        return self._make_request('PUT', endpoint, json=json, data=data)

    def delete(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """DELETE request"""
        return self._make_request('DELETE', endpoint, params=params)

    def patch(self, endpoint: str, json: Optional[Dict] = None) -> requests.Response:
        """PATCH request"""
        return self._make_request('PATCH', endpoint, json=json)

    def test_connection(self) -> bool:
        """
        Test API connection
        Developer: Update this to test actual health/status endpoint
        Returns:
            True if connection successful, False otherwise
        """
        try:
            if not self.base_url:
                print("API connection test skipped: base_url not configured")
                return False

            # Developer: Replace '/health' with your actual health check endpoint
            # response = self.get('/health')
            # return response.status_code == 200

            # For now, just test if URL is reachable
            response = requests.get(self.base_url, timeout=5)
            self._connection_tested = True
            return True
        except Exception as e:
            print(f"API connection failed: {e}")
            return False

    def get_config(self) -> Dict:
        """Returns current API configuration"""
        return {
            'environment': 'stage' if self.env.is_stage() else 'prod',
            'base_url': self.base_url,
            'has_api_key': bool(self.api_key),
            'timeout': self.timeout,
            'connection_tested': self._connection_tested
        }


# Global instance
_api_config = APIConfig()


# Convenience functions
def get_api_config() -> APIConfig:
    """Returns global API config instance"""
    return _api_config


def get_endpoint(endpoint_name: str, **kwargs) -> str:
    """
    Get endpoint URL
    Args:
        endpoint_name: Name of the endpoint
        **kwargs: Values for URL formatting
    Returns:
        Full endpoint URL
    """
    return _api_config.get_endpoint(endpoint_name, **kwargs)


def test_connection() -> bool:
    """Test API connection"""
    return _api_config.test_connection()

# ---
# Update log:
# - 2026-02-26 22:18
