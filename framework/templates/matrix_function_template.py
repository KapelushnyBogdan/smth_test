"""
Matrix Function Template
Matrices with comprehensive pytest features and validation

Includes:
- pytest fixtures
- pytest markers (integration, smoke, api, db, etc.)
- pytest.mark.parametrize
- hypothesis property-based testing
- assertpy fluent assertions
- pytest-check multiple failures
- pytest-timeout
- pytest-dependency
"""
import pytest
from typing import Dict, Any, List
from hypothesis import given, strategies as st, assume
from assertpy import assert_that
from pytest_check import check
from pydantic import ValidationError

from functions.entity_functions import summon_entity, check_entity, banish_entity, update_entity
from functions.db_check_functions import check_valhalla_table, verify_entity_status
from utils.test_helpers import (
    assert_response_code,
    assert_db_record_exists,
    assert_db_record_not_exists,
    assert_response_contains
)
from utils.db_connector import DBConnector
from utils.api_client import APIClient


# ==================== Fixtures ====================

@pytest.fixture(scope="function")
def db_connection() -> DBConnector:
    """Database connection fixture with auto cleanup"""
    db = DBConnector()
    db.connect()
    yield db
    db.disconnect()


@pytest.fixture(scope="function")
def api_client() -> APIClient:
    """API client fixture"""
    return APIClient()


@pytest.fixture(scope="function", autouse=False)
def cleanup_test_entities(db_connection):
    """
    Fixture to clean up test entities after test
    Use autouse=True to apply to all tests, or add as parameter
    """
    yield
    # Cleanup after test
    db_connection.execute_query(
        "DELETE FROM valhalla_table WHERE entity_id LIKE %s",
        ('test_%',)
    )


@pytest.fixture(scope="function")
def sample_entity_model():
    """Fixture providing sample validated entity model"""
    from templates.models_template import EntitySummonModel

    return EntitySummonModel(
        entity_id='fixture_entity_001',
        realm='asgard',
        attribute='strength',
        entity_type='warrior',
        power_level=75
    )


# ==================== Matrix Functions with Pytest Features ====================

@pytest.mark.integration
@pytest.mark.api
@pytest.mark.db
@pytest.mark.timeout(30)
def entity_summoning_workflow(summon_model, db: DBConnector = None):
    """
    Matrix function: Entity summoning workflow with comprehensive validation

    Workflow:
    1. Validate model
    2. Send POST request using model payload
    3. Verify API response with fluent assertions
    4. Check entity exists in DB
    5. Verify entity status
    6. Return result

    Args:
        summon_model: EntitySummonModel instance (validated)
        db: Database connector (optional)

    Returns:
        Dict with test results
    """
    if db is None:
        db = DBConnector()
        should_close = True
    else:
        should_close = False

    results = {
        'success': True,
        'errors': []
    }

    try:
        # Step 1: Validate model (Pydantic validation)
        summon_model.model_validate(summon_model.model_dump())

        # Optional: Validate against JSON schema
        summon_model.validate_json_schema()

        # Step 2: Send POST request using model payload
        payload = summon_model.to_payload()
        response = summon_entity(**payload)

        # Step 3: Verify response with fluent assertions (assertpy)
        assert_that(response).is_not_none()
        assert_that(response.status_code).is_equal_to(summon_model.expected_code)

        if summon_model.expected_code == 201:
            # Success case - additional checks
            assert_that(response.json()).contains_key('entity_id', 'status')
            assert_that(response.json()['entity_id']).is_equal_to(summon_model.entity_id)

        # Step 4: Check DB if expected
        if summon_model.should_exist_in_db:
            assert_db_record_exists(
                db,
                'valhalla_table',
                'entity_id',
                summon_model.entity_id
            )

            # Verify with fluent assertion
            exists = db.check_record_exists('valhalla_table', 'entity_id', summon_model.entity_id)
            assert_that(exists).is_true()

    except (AssertionError, ValidationError) as e:
        results['success'] = False
        results['errors'].append(str(e))

    finally:
        if should_close:
            db.disconnect()

    return results


@pytest.mark.integration
@pytest.mark.slow
@pytest.mark.critical
@pytest.mark.timeout(60)
@pytest.mark.dependency()
def entity_lifecycle_workflow(scenario_models: Dict[str, Any], db: DBConnector = None):
    """
    Matrix function: Full entity lifecycle with multiple checks

    Uses pytest-check to report all failures, not just first one

    Workflow:
    1. Summon entity (POST)
    2. Verify summoning (GET + DB check) with multiple checks
    3. Update entity (PUT) if update model provided
    4. Banish entity (DELETE)
    5. Verify banishment (GET + DB check)

    Args:
        scenario_models: Dict with model instances
        db: Database connector

    Returns:
        Dict with test results
    """
    if db is None:
        db = DBConnector()
        should_close = True
    else:
        should_close = False

    results = {
        'success': True,
        'errors': [],
        'steps_completed': []
    }

    try:
        # Step 1: Summon entity
        summon_model = scenario_models['summon']
        payload = summon_model.to_payload()
        response = summon_entity(**payload)

        # Multiple checks using pytest-check
        with check:
            assert_that(response.status_code).is_equal_to(summon_model.expected_code)
        with check:
            assert_that(response.json()).contains_key('entity_id')
        with check:
            assert_that(response.json()['entity_id']).is_equal_to(summon_model.entity_id)

        results['steps_completed'].append('summon')

        # Step 2: Verify summoning with multiple checks
        with check:
            exists = db.check_record_exists('valhalla_table', 'entity_id', summon_model.entity_id)
            assert_that(exists).is_true()

        if 'check_after_summon' in scenario_models:
            check_model = scenario_models['check_after_summon']
            response = check_entity(check_model.entity_id)

            with check:
                assert_that(response.status_code).is_equal_to(check_model.expected_code)
            with check:
                assert_that(response.json()['status']).is_equal_to(check_model.expected_status)

            results['steps_completed'].append('check_after_summon')

        # Step 3: Update entity if update model provided
        if 'update' in scenario_models:
            update_model = scenario_models['update']
            payload = update_model.to_payload()
            response = update_entity(**payload)

            with check:
                assert_that(response.status_code).is_equal_to(update_model.expected_code)

            results['steps_completed'].append('update')

            # Verify update
            if 'check_after_update' in scenario_models:
                check_model = scenario_models['check_after_update']
                response = check_entity(check_model.entity_id)

                with check:
                    assert_that(response.status_code).is_equal_to(check_model.expected_code)

                results['steps_completed'].append('check_after_update')

        # Step 4: Banish entity
        banish_model = scenario_models['banish']
        payload = banish_model.to_payload()
        response = banish_entity(**payload)

        with check:
            assert_that(response.status_code).is_equal_to(banish_model.expected_code)

        results['steps_completed'].append('banish')

        # Step 5: Verify banishment
        if banish_model.should_not_exist_in_db:
            with check:
                exists = db.check_record_exists('valhalla_table', 'entity_id', banish_model.entity_id)
                assert_that(exists).is_false()

            results['steps_completed'].append('verify_banishment')

    except (AssertionError, ValidationError) as e:
        results['success'] = False
        results['errors'].append(str(e))

    finally:
        if should_close:
            db.disconnect()

    return results


# ==================== Parametrized Tests ====================

@pytest.mark.parametrize(
    "scenario",
    [
        # Scenarios will be injected here from scenario_data_template
        # pytest.param(scenario_1, id="valid_warrior"),
        # pytest.param(scenario_2, id="valid_mage"),
        # pytest.param(scenario_3, id="invalid_realm"),
    ]
)
@pytest.mark.smoke
def test_entity_workflow_parametrized(scenario, db_connection, cleanup_test_entities):
    """
    Parametrized test using multiple scenarios
    Runs once for each scenario

    Args:
        scenario: Scenario dict with model instances
        db_connection: DB fixture
        cleanup_test_entities: Cleanup fixture
    """
    if 'summon' in scenario and 'banish' in scenario:
        # Full lifecycle
        result = entity_lifecycle_workflow(scenario, db_connection)
    else:
        # Simple summoning
        result = entity_summoning_workflow(scenario['summon'], db_connection)

    assert_that(result['success']).is_true()
    assert_that(result['errors']).is_empty()


# ==================== Property-Based Testing with Hypothesis ====================

@pytest.mark.unit
@pytest.mark.fast
@given(
    entity_id=st.text(min_size=5, max_size=30).map(lambda s: f"test_{s}"),
    realm=st.sampled_from(['asgard', 'midgard', 'valhalla']),
    attribute=st.text(min_size=1, max_size=20),
    power_level=st.integers(min_value=1, max_value=100)
)
def test_entity_model_properties(entity_id, realm, attribute, power_level):
    """
    Property-based test: EntitySummonModel validation

    Tests that model validation works correctly for any valid inputs
    """
    from templates.models_template import EntitySummonModel

    # Determine entity type based on power level
    if power_level >= 70:
        entity_type = 'warrior'
        assume(power_level >= 30)  # Warriors need power >= 30
    elif power_level >= 40:
        entity_type = 'mage'
    else:
        entity_type = 'rogue'

    # Create model - should not raise for valid inputs
    model = EntitySummonModel(
        entity_id=entity_id,
        realm=realm,
        attribute=attribute,
        entity_type=entity_type,
        power_level=power_level
    )

    # Properties that should always hold
    assert_that(len(model.entity_id)).is_greater_than(0)
    assert_that(model.realm).is_in('asgard', 'midgard', 'valhalla')
    assert_that(model.power_level).is_between(1, 100)

    # Payload should be valid dict
    payload = model.to_payload()
    assert_that(payload).is_instance_of(dict)
    assert_that(payload).contains_key('id', 'realm', 'type')


# ==================== Repeated Tests ====================

@pytest.mark.repeat(5)
@pytest.mark.fast
def test_entity_summoning_stability(sample_entity_model, db_connection):
    """
    Test repeated 5 times to check for flakiness

    Args:
        sample_entity_model: Fixture with sample model
        db_connection: DB fixture
    """
    result = entity_summoning_workflow(sample_entity_model, db_connection)
    assert_that(result['success']).is_true()


# ==================== Dependency Tests ====================

@pytest.mark.dependency()
@pytest.mark.ordering(1)
def test_setup_test_data(db_connection):
    """
    First test in dependency chain
    Sets up test data for other tests
    """
    # Setup test data
    db_connection.execute_query(
        "INSERT INTO test_config (key, value) VALUES (%s, %s)",
        ('test_ready', 'true')
    )
    assert True


@pytest.mark.dependency(depends=["test_setup_test_data"])
@pytest.mark.ordering(2)
def test_use_test_data(db_connection):
    """
    Second test - only runs if test_setup_test_data passes
    Uses data from setup test
    """
    result = db_connection.execute_query(
        "SELECT value FROM test_config WHERE key = %s",
        ('test_ready',)
    )
    assert_that(result).is_not_empty()
    assert_that(result[0][0]).is_equal_to('true')


# ==================== Benchmark Tests ====================

@pytest.mark.benchmark
def test_entity_summoning_performance(benchmark, sample_entity_model, db_connection):
    """
    Performance benchmark test

    Args:
        benchmark: pytest-benchmark fixture
        sample_entity_model: Sample entity
        db_connection: DB connection
    """
    # Benchmark the workflow
    result = benchmark(entity_summoning_workflow, sample_entity_model, db_connection)
    assert_that(result['success']).is_true()


# Developer: Add more matrix workflow functions as needed
# Each matrix uses pytest features:
# - Fixtures for setup/teardown
# - Markers for organization
# - Parametrize for multiple test cases
# - Property-based testing with Hypothesis
# - Fluent assertions with AssertPy
# - Multiple checks with pytest-check
# - Dependencies between tests
# - Performance benchmarking

# ---
# Update log:
# - 2026-02-26 22:18
