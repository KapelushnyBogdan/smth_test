# Testing Guide - Pytest and Validation

Comprehensive guide for using pytest plugins and validation libraries.

## Pytest Plugins Available

### Core Testing
- **pytest** - Test framework
- **pytest-asyncio** - Async test support
- **pytest-mock** - Mocking support

### Execution & Performance
- **pytest-xdist** - Parallel test execution (`-n auto`)
- **pytest-timeout** - Test timeouts
- **pytest-benchmark** - Performance benchmarking
- **pytest-repeat** - Repeat tests

### Reporting & Output
- **pytest-html** - HTML test reports
- **pytest-cov** - Code coverage
- **pytest-sugar** - Better test output
- **pytest-instafail** - Show failures instantly

### Test Organization
- **pytest-ordering** - Control test execution order
- **pytest-dependency** - Test dependencies
- **pytest-env** - Environment variables

### Validation & Assertions
- **pytest-check** - Multiple failures per test
- **hypothesis** - Property-based testing
- **assertpy** - Fluent assertions

## Data Validation Libraries

### Pydantic
Type validation with Python type hints:

```python
from pydantic import BaseModel, Field

class EntityModel(BaseModel):
    entity_id: str = Field(..., min_length=1)
    realm: str = Field(..., pattern="^(asgard|midgard)$")
    power: int = Field(ge=1, le=100)
```

### JSON Schema
Validate JSON against schema:

```python
import jsonschema

schema = {
    "type": "object",
    "properties": {
        "id": {"type": "string"},
        "realm": {"enum": ["asgard", "midgard"]}
    }
}

jsonschema.validate(instance=data, schema=schema)
```

### Cerberus
Data validation:

```python
from cerberus import Validator

schema = {
    'entity_id': {'type': 'string', 'minlength': 1},
    'realm': {'type': 'string', 'allowed': ['asgard', 'midgard']}
}

v = Validator(schema)
v.validate(document)
```

### Marshmallow
Serialization and validation:

```python
from marshmallow import Schema, fields, validate

class EntitySchema(Schema):
    entity_id = fields.Str(required=True, validate=validate.Length(min=1))
    realm = fields.Str(validate=validate.OneOf(['asgard', 'midgard']))
```

## Running Tests

### Basic
```bash
pytest                              # Run all tests
pytest tests/scenarios/             # Run specific folder
pytest tests/scenarios/test_file.py # Run specific file
pytest -k "test_entity"             # Run tests matching pattern
```

### With Markers
```bash
pytest -m integration               # Run integration tests
pytest -m "not slow"                # Skip slow tests
pytest -m "smoke and critical"      # Run smoke AND critical
pytest --run-slow                   # Include slow tests
```

### Parallel Execution
```bash
pytest -n auto                      # Auto detect CPU cores
pytest -n 4                         # Use 4 workers
```

### With Coverage
```bash
pytest --cov                        # Run with coverage
pytest --cov --cov-report=html      # HTML coverage report
```

### With HTML Report
```bash
pytest --html=reports/test_report.html --self-contained-html
```

### Environment
```bash
pytest --env=stage                  # Run on stage
pytest --env=prod                   # Run on prod
```

### Verbose Output
```bash
pytest -v                           # Verbose
pytest -vv                          # Very verbose
pytest -s                           # Show print statements
```

## Writing Tests

### Basic Test
```python
def test_example():
    assert True
```

### With Fixtures
```python
@pytest.fixture
def db_connection():
    db = DBConnector()
    db.connect()
    yield db
    db.disconnect()

def test_with_db(db_connection):
    result = db_connection.execute_query("SELECT 1")
    assert result is not None
```

### With Markers
```python
@pytest.mark.integration
@pytest.mark.slow
def test_full_workflow():
    # test code
    pass
```

### Parametrized
```python
@pytest.mark.parametrize(
    "input,expected",
    [
        ("asgard", True),
        ("invalid", False),
    ],
    ids=["valid", "invalid"]
)
def test_realm_validation(input, expected):
    result = validate_realm(input)
    assert result == expected
```

### Property-Based (Hypothesis)
```python
from hypothesis import given, strategies as st

@given(
    entity_id=st.text(min_size=1),
    power=st.integers(min_value=1, max_value=100)
)
def test_properties(entity_id, power):
    # Test holds for any valid inputs
    assert len(entity_id) > 0
    assert 1 <= power <= 100
```

### Multiple Checks
```python
from pytest_check import check

def test_multiple():
    with check:
        assert response['status'] == 'success'
    with check:
        assert response['code'] == 201
    # All failures reported
```

### Fluent Assertions
```python
from assertpy import assert_that

def test_fluent():
    assert_that(response).contains_key('status', 'code')
    assert_that(response['code']).is_between(200, 299)
```

### With Timeout
```python
@pytest.mark.timeout(5)
def test_fast_operation():
    # Must complete in 5 seconds
    pass
```

### Repeated
```python
@pytest.mark.repeat(10)
def test_flaky():
    # Runs 10 times
    pass
```

### Dependencies
```python
@pytest.mark.dependency()
def test_setup():
    pass

@pytest.mark.dependency(depends=["test_setup"])
def test_main():
    # Only runs if test_setup passes
    pass
```

## Configuration

All pytest settings in `pytest.ini`:
- Test discovery paths
- Markers
- Coverage options
- Parallel execution
- HTML reports
- Timeouts

## Best Practices

1. **Use markers** to organize tests
2. **Use fixtures** for setup/teardown
3. **Use parametrize** for multiple test cases
4. **Use property-based testing** for edge cases
5. **Use validation libraries** for payload checks
6. **Use fluent assertions** for readability
7. **Use parallel execution** for speed
8. **Use coverage** to find untested code
9. **Use HTML reports** for stakeholders
10. **Use check** for multiple assertions per test

---
**Update log:**
- 2026-02-26 22:18
