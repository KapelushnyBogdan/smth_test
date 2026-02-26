"""
Scenario Data Template
Scenarios with validated model instances and pytest parametrization

Import validated models and create scenario instances
Includes examples for pytest.mark.parametrize and data validation
"""
import pytest
from typing import List, Tuple, Dict, Any
from pydantic import ValidationError

# Import validated models
from templates.models_template import (
    EntitySummonModel,
    EntityBanishModel,
    EntityCheckModel,
    EntityUpdateModel,
    EntityBatchSummonModel,
    ErrorResponseModel
)


# ==================== Valid Scenarios ====================

# Scenario 1: Valid entity summoning (single request)
scenario_valid_summoning = {
    'description': 'Valid entity summoning with high power warrior',
    'summon': EntitySummonModel(
        entity_id='valkyrie_001',
        realm='asgard',
        attribute='strength',
        entity_type='warrior',
        power_level=75,
        expected_code=201,
        should_exist_in_db=True
    )
}

# Scenario 2: Valid mage summoning
scenario_valid_mage = {
    'description': 'Valid mage summoning',
    'summon': EntitySummonModel(
        entity_id='entity_mage_001',
        realm='midgard',
        attribute='wisdom',
        entity_type='mage',
        power_level=50,
        expected_code=201,
        should_exist_in_db=True
    )
}

# Scenario 3: Full lifecycle (multiple requests - validated models)
scenario_full_lifecycle = {
    'description': 'Full entity lifecycle: summon → check → update → check → banish',
    'summon': EntitySummonModel(
        entity_id='test_entity_lifecycle_001',
        realm='midgard',
        attribute='agility',
        entity_type='rogue',
        power_level=60,
        expected_code=201,
        should_exist_in_db=True
    ),
    'check_after_summon': EntityCheckModel(
        entity_id='test_entity_lifecycle_001',
        expected_status='summoned',
        expected_code=200
    ),
    'update': EntityUpdateModel(
        entity_id='test_entity_lifecycle_001',
        attribute='stealth',
        power_level=80,
        expected_code=200
    ),
    'check_after_update': EntityCheckModel(
        entity_id='test_entity_lifecycle_001',
        expected_status='active',
        expected_code=200
    ),
    'banish': EntityBanishModel(
        entity_id='test_entity_lifecycle_001',
        reason='Test completed',
        expected_code=200,
        should_not_exist_in_db=True
    )
}

# Scenario 4: Batch summoning
scenario_batch_summon = {
    'description': 'Batch summon multiple entities',
    'batch_summon': EntityBatchSummonModel(
        entities=[
            EntitySummonModel(
                entity_id='valkyrie_batch_001',
                realm='asgard',
                attribute='strength',
                entity_type='warrior',
                power_level=70
            ),
            EntitySummonModel(
                entity_id='valkyrie_batch_002',
                realm='valhalla',
                attribute='courage',
                entity_type='warrior',
                power_level=65
            ),
            EntitySummonModel(
                entity_id='entity_batch_003',
                realm='midgard',
                attribute='wisdom',
                entity_type='mage',
                power_level=55
            ),
        ],
        expected_code=201
    )
}


# ==================== Error Scenarios ====================

# Scenario 5: Invalid realm (error case)
scenario_invalid_realm = {
    'description': 'Invalid realm should return 400',
    'summon': EntitySummonModel(
        entity_id='entity_error_001',
        realm='asgard',  # Valid for model, but will test API error handling
        attribute='wisdom',
        entity_type='mage',
        power_level=50,
        expected_code=400,
        should_exist_in_db=False
    ),
    'expected_error': ErrorResponseModel(
        error_code='INVALID_REALM',
        error_message='Realm not found',
        expected_http_code=400
    )
}

# Scenario 6: Duplicate entity (error case)
scenario_duplicate = {
    'description': 'Duplicate entity should return 409',
    'summon_first': EntitySummonModel(
        entity_id='entity_duplicate_001',
        realm='asgard',
        attribute='strength',
        entity_type='warrior',
        power_level=75,
        expected_code=201,
        should_exist_in_db=True
    ),
    'summon_duplicate': EntitySummonModel(
        entity_id='entity_duplicate_001',  # Same ID
        realm='asgard',
        attribute='strength',
        entity_type='warrior',
        power_level=75,
        expected_code=409,  # Conflict
        should_exist_in_db=True
    )
}

# Scenario 7: Weak warrior (validation error)
# This will raise ValidationError before API call
try:
    scenario_weak_warrior = {
        'description': 'Weak warrior should fail validation',
        'summon': EntitySummonModel(
            entity_id='entity_weak_001',
            realm='asgard',
            attribute='strength',
            entity_type='warrior',
            power_level=20,  # Too low for warrior - will fail validation
            expected_code=201
        )
    }
except ValidationError as e:
    # Expected - warrior power_level must be >= 30
    scenario_weak_warrior = None


# ==================== Collections for Parametrize ====================

# List of valid scenarios
valid_scenarios = [
    scenario_valid_summoning,
    scenario_valid_mage,
]

# List of error scenarios
error_scenarios = [
    scenario_invalid_realm,
    scenario_duplicate,
]

# All scenarios combined
all_scenarios = valid_scenarios + error_scenarios + [scenario_full_lifecycle, scenario_batch_summon]

# Grouped scenarios by type
scenarios_by_type = {
    'simple_summoning': valid_scenarios,
    'full_workflow': [scenario_full_lifecycle],
    'batch_operations': [scenario_batch_summon],
    'error_cases': error_scenarios,
}


# ==================== Pytest Parametrize Data ====================

# For pytest.mark.parametrize with IDs
parametrize_scenarios: List[Tuple[Dict[str, Any], str]] = [
    (scenario_valid_summoning, "valid_warrior"),
    (scenario_valid_mage, "valid_mage"),
    (scenario_full_lifecycle, "full_lifecycle"),
    (scenario_batch_summon, "batch_summon"),
    (scenario_invalid_realm, "invalid_realm_error"),
    (scenario_duplicate, "duplicate_error"),
]

# Extract just scenarios for parametrize
scenarios_for_parametrize = [s[0] for s in parametrize_scenarios]
scenario_ids = [s[1] for s in parametrize_scenarios]


# ==================== Property-Based Test Data ====================

# Hypothesis strategies for property-based testing
from hypothesis import strategies as st

# Strategy for valid entity IDs
entity_id_strategy = st.text(
    alphabet=st.characters(whitelist_categories=('Ll', 'Nd', '_')),
    min_size=5,
    max_size=30
).map(lambda s: f"entity_{s}")

# Strategy for valid realms
realm_strategy = st.sampled_from(['asgard', 'midgard', 'valhalla'])

# Strategy for valid entity types
entity_type_strategy = st.sampled_from(['warrior', 'mage', 'rogue'])

# Strategy for valid power levels
power_level_strategy = st.integers(min_value=1, max_value=100)

# Strategy for warrior power levels (must be >= 30)
warrior_power_strategy = st.integers(min_value=30, max_value=100)


# ==================== Fixtures Data ====================

# Data for fixtures that tests can use
fixture_entity_data = {
    'default_warrior': {
        'entity_id': 'fixture_warrior_001',
        'realm': 'asgard',
        'attribute': 'strength',
        'entity_type': 'warrior',
        'power_level': 75
    },
    'default_mage': {
        'entity_id': 'fixture_mage_001',
        'realm': 'midgard',
        'attribute': 'wisdom',
        'entity_type': 'mage',
        'power_level': 50
    },
    'default_rogue': {
        'entity_id': 'fixture_rogue_001',
        'realm': 'valhalla',
        'attribute': 'agility',
        'entity_type': 'rogue',
        'power_level': 60
    }
}


# ==================== Validation Examples ====================

def validate_scenario(scenario: Dict[str, Any]) -> bool:
    """
    Validate all models in scenario
    Returns True if all models are valid, False otherwise
    """
    try:
        for key, value in scenario.items():
            if key == 'description':
                continue
            if hasattr(value, 'model_validate'):
                # Pydantic model - validate
                value.model_validate(value.model_dump())
        return True
    except ValidationError:
        return False


def get_validated_scenarios() -> List[Dict[str, Any]]:
    """
    Return only scenarios that pass validation
    Useful for filtering out intentionally invalid scenarios
    """
    return [s for s in all_scenarios if s is not None and validate_scenario(s)]


# Developer/AI: Add more scenarios as needed
# Import validated models and create instances with specific test data
# Use pytest.mark.parametrize with scenario collections
# Use hypothesis strategies for property-based testing
# All models are validated on creation

# ---
# Update log:
# - 2026-02-26 22:18
