"""
Pytest Configuration
Fixtures and hooks available to all tests
"""
import pytest
from typing import Generator
from utils.db_connector import DBConnector
from utils.api_client import APIClient
from config.environment import get_env_config


# ==================== Fixtures ====================

@pytest.fixture(scope="session")
def env_config():
    """Environment configuration fixture"""
    return get_env_config()


@pytest.fixture(scope="function")
def db_connection() -> Generator[DBConnector, None, None]:
    """
    Database connection fixture
    Automatically connects and disconnects
    """
    db = DBConnector()
    db.connect()
    yield db
    db.disconnect()


@pytest.fixture(scope="session")
def db_connection_session() -> Generator[DBConnector, None, None]:
    """
    Session-scoped database connection
    Shared across all tests in session
    """
    db = DBConnector()
    db.connect()
    yield db
    db.disconnect()


@pytest.fixture(scope="function")
def api_client() -> APIClient:
    """API client fixture"""
    return APIClient()


@pytest.fixture(scope="function")
def clean_db_entities(db_connection):
    """
    Fixture to clean up test entities after test
    Usage: Add as parameter to test function
    """
    yield
    # Cleanup after test
    db_connection.execute_query("DELETE FROM valhalla_table WHERE entity_id LIKE 'test_%'")


# ==================== Hooks ====================

def pytest_configure(config):
    """Pytest configuration hook"""
    # Create reports directory
    import os
    os.makedirs('reports', exist_ok=True)


def pytest_collection_modifyitems(config, items):
    """
    Modify test items after collection
    Auto-add markers based on test location/name
    """
    for item in items:
        # Add integration marker to tests in matrices folder
        if "matrices" in str(item.fspath):
            item.add_marker(pytest.mark.integration)

        # Add api marker to tests with api in name
        if "api" in item.name:
            item.add_marker(pytest.mark.api)

        # Add db marker to tests with db in name
        if "db" in item.name or "database" in item.name:
            item.add_marker(pytest.mark.db)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test results
    Useful for custom reporting or cleanup based on test outcome
    """
    outcome = yield
    result = outcome.get_result()

    # Store result in item for access in fixtures
    setattr(item, f"result_{result.when}", result)


# ==================== Custom Markers ====================

def pytest_addoption(parser):
    """Add custom command line options"""
    parser.addoption(
        "--env",
        action="store",
        default="stage",
        help="Environment to run tests: stage or prod"
    )
    parser.addoption(
        "--run-slow",
        action="store_true",
        default=False,
        help="Run slow tests"
    )


def pytest_runtest_setup(item):
    """
    Setup hook - runs before each test
    Skip slow tests unless --run-slow is provided
    """
    if "slow" in item.keywords and not item.config.getoption("--run-slow"):
        pytest.skip("Slow test skipped (use --run-slow to run)")


# ==================== Parametrize Helpers ====================

def pytest_generate_tests(metafunc):
    """
    Generate test parametrizations dynamically
    Allows for dynamic parametrize based on config
    """
    # Example: parametrize environment if test has env parameter
    if "test_env" in metafunc.fixturenames:
        env = metafunc.config.getoption("--env")
        metafunc.parametrize("test_env", [env])

# ---
# Update log:
# - 2026-02-26 22:18
