"""
Test Helpers
Common testing utilities
"""
import json
from typing import Any, Dict

def assert_response_code(response, expected_code: int, message: str = ""):
    """
    Assert response status code
    Args:
        response: API response object
        expected_code: Expected status code
        message: Optional assertion message
    """
    actual_code = response.status_code
    if actual_code != expected_code:
        error_msg = f"Expected status code {expected_code}, got {actual_code}"
        if message:
            error_msg = f"{message}: {error_msg}"
        raise AssertionError(error_msg)

def assert_response_contains(response, key: str, message: str = ""):
    """
    Assert response JSON contains key
    Args:
        response: API response object
        key: Key to check for
        message: Optional assertion message
    """
    try:
        data = response.json()
        if key not in data:
            error_msg = f"Key '{key}' not found in response"
            if message:
                error_msg = f"{message}: {error_msg}"
            raise AssertionError(error_msg)
    except json.JSONDecodeError:
        raise AssertionError("Response is not valid JSON")

def assert_db_record_exists(db_connector, table_name: str, column: str, value: Any, message: str = ""):
    """
    Assert database record exists
    Args:
        db_connector: Database connector instance
        table_name: Table to check
        column: Column to match
        value: Value to find
        message: Optional assertion message
    """
    exists = db_connector.check_record_exists(table_name, column, value)
    if not exists:
        error_msg = f"Record with {column}={value} not found in {table_name}"
        if message:
            error_msg = f"{message}: {error_msg}"
        raise AssertionError(error_msg)

def assert_db_record_not_exists(db_connector, table_name: str, column: str, value: Any, message: str = ""):
    """
    Assert database record does not exist
    Args:
        db_connector: Database connector instance
        table_name: Table to check
        column: Column to match
        value: Value to check
        message: Optional assertion message
    """
    exists = db_connector.check_record_exists(table_name, column, value)
    if exists:
        error_msg = f"Record with {column}={value} found in {table_name} but should not exist"
        if message:
            error_msg = f"{message}: {error_msg}"
        raise AssertionError(error_msg)

def create_payload(**kwargs) -> Dict:
    """
    Create API payload from keyword arguments
    Args:
        **kwargs: Key-value pairs for payload
    Returns:
        Dictionary payload
    """
    return {k: v for k, v in kwargs.items() if v is not None}

# ---
# Update log:
# - 2026-02-26 22:18
