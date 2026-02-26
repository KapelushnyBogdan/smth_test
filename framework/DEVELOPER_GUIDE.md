# Mjolnir Framework - Developer Guide

Step-by-step guide for updating framework for specific service testing.

## Step 1: Configure Environment

1. Copy `.env.template` to `.env`
2. Fill in environment variables:
   ```
   ENVIRONMENT=stage

   # Database
   DB_HOST=your_db_host
   DB_PORT=5432
   DB_NAME=your_database
   DB_USER=your_user
   DB_PASSWORD=your_password

   # API - Stage
   API_STAGE_BASE_URL=https://stage-api.yourservice.com
   API_STAGE_KEY=your_stage_api_key

   # API - Prod
   API_PROD_BASE_URL=https://api.yourservice.com
   API_PROD_KEY=your_prod_api_key

   # API - Common
   API_TIMEOUT=30

   # AI
   ANTHROPIC_API_KEY=your_anthropic_key
   ```

**Note:** Framework automatically selects stage or prod configuration based on ENVIRONMENT variable.

## Step 2: Configure API Endpoints

Edit `config/api_config.py`:

```python
ENDPOINTS = {
    'summon_entity': '/api/v1/entities/summon',
    'banish_entity': '/api/v1/entities/{entity_id}/banish',
    'check_entity': '/api/v1/entities/{entity_id}/status',
    # Add all your endpoints here
}
```

## Step 3: Test Connections

Run connection tests:
```bash
python -c "from config.db_config import test_connection as test_db; test_db()"
python -c "from config.api_config import test_connection as test_api; test_api()"
```

## Step 4: Implement Functions

### Entity Functions (`functions/entity_functions.py`)

Implement your business logic functions:

```python
def summon_entity(entity_id: str, realm: str, attribute: str, entity_type: str):
    """Your implementation"""
    payload = {
        'id': entity_id,
        'realm': realm,
        'attribute': attribute,
        'type': entity_type
    }
    endpoint = get_endpoint('summon_entity')
    response = api_client.post(endpoint, json=payload)
    return response
```

**Important**: Test your payloads manually to ensure API accepts them.

### DB Check Functions (`functions/db_check_functions.py`)

Implement database verification functions:

```python
def check_valhalla_table(entity_id: str) -> bool:
    """Your implementation"""
    return db_connector.check_record_exists(
        'valhalla_table',
        'entity_id',
        entity_id
    )
```

### Validation Functions (`functions/validation_functions.py`)

Implement validation logic:

```python
def validate_realm(realm: str) -> bool:
    """Your implementation"""
    valid_realms = ['asgard', 'midgard', 'valhalla']
    return realm in valid_realms
```

## Step 5: Create Basic Test Examples

Create 1-2 basic test examples for AI to reference.

Example in `tests/scenarios/example_basic_test.py`:

```python
import pytest
from functions.entity_functions import summon_entity, banish_entity
from utils.test_helpers import assert_response_code

def test_basic_entity_workflow():
    # Summon
    response = summon_entity('test_001', 'asgard', 'strength', 'warrior')
    assert_response_code(response, 201)

    # Banish
    response = banish_entity('test_001')
    assert_response_code(response, 200)
```

## Step 6: Test Your Implementation

Run basic tests:
```bash
pytest tests/scenarios/example_basic_test.py -v
```

## Step 7: Push to Tester's Git Space

1. Commit your changes
2. Push to tester's git repository
3. Notify tester that framework is ready

## What You've Completed

- ✓ Environment configured
- ✓ Database connection tested
- ✓ API connection tested
- ✓ Endpoints documented
- ✓ Functions implemented with correct payloads
- ✓ DB check functions implemented
- ✓ Validation functions implemented
- ✓ Basic test examples created

## What Tester Will Do

Tester will:
1. Pull the repository
2. Run setup script
3. Write detailed test scenarios in natural language
4. AI will generate test code using your functions
5. Run tests on stage and prod

## Notes

- AI will ONLY invoke your functions, not create new ones
- Test your payloads thoroughly before handing off
- Ensure all connection configs are correct
- Document any special requirements in comments

---
**Update log:**
- 2026-02-26 22:18
