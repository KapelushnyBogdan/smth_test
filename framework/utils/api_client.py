"""
API Client
Utility wrapper for API requests

Note: This is a convenience wrapper around APIConfig.
For direct access, use: from config.api_config import get_api_config
"""
import requests
from config.api_config import get_api_config, get_endpoint


class APIClient:
    """
    API client wrapper
    Delegates all operations to APIConfig singleton
    """
    def __init__(self):
        # Get the global APIConfig instance
        self._api = get_api_config()

    @property
    def base_url(self):
        """Access base URL"""
        return self._api.base_url

    @property
    def timeout(self):
        """Access timeout"""
        return self._api.timeout

    @property
    def headers(self):
        """Access headers"""
        return self._api.headers

    def get_endpoint(self, endpoint_name: str, **kwargs) -> str:
        """Get endpoint URL with optional formatting"""
        return self._api.get_endpoint(endpoint_name, **kwargs)

    def get(self, endpoint, params=None):
        """GET request"""
        return self._api.get(endpoint, params=params)

    def post(self, endpoint, json=None, data=None):
        """POST request"""
        return self._api.post(endpoint, json=json, data=data)

    def put(self, endpoint, json=None, data=None):
        """PUT request"""
        return self._api.put(endpoint, json=json, data=data)

    def delete(self, endpoint, params=None):
        """DELETE request"""
        return self._api.delete(endpoint, params=params)

    def patch(self, endpoint, json=None):
        """PATCH request"""
        return self._api.patch(endpoint, json=json)

    def check_status_code(self, response, expected_code):
        """
        Check if response status code matches expected
        Args:
            response: Response object
            expected_code: Expected status code
        Returns:
            True if matches, False otherwise
        """
        return response.status_code == expected_code

# ---
# Update log:
# - 2026-02-26 22:18
