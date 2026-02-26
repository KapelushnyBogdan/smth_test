# Templates

Starter templates with pytest and validation.

## Files

- `models_template.py` - Pydantic models with validation
- `scenario_data_template.py` - Model instances with test data
- `matrix_function_template.py` - Workflow functions with pytest

## Models

```python
from pydantic import BaseModel, Field, field_validator

class EntitySummonModel(BaseModel):
    entity_id: str = Field(..., min_length=1)
    realm: str = Field(..., pattern="^(asgard|midgard|valhalla)$")
    power_level: int = Field(ge=1, le=100)

    @field_validator('entity_id')
    @classmethod
    def validate_entity_id(cls, v: str) -> str:
        if not v.startswith('entity_'):
            raise ValueError('Must start with entity_')
        return v

    def to_payload(self) -> dict:
        return {'id': self.entity_id, 'realm': self.realm}
```

## Scenarios

```python
from templates.models_template import EntitySummonModel

scenario_valid = {
    'description': 'Valid summoning',
    'summon': EntitySummonModel(
        entity_id='test_001',
        realm='asgard',
        power_level=75
    )
}

parametrize_scenarios = [
    (scenario_valid, "valid_case"),
]
```

## Matrices

```python
@pytest.mark.integration
@pytest.mark.timeout(30)
def entity_summoning_workflow(summon_model, db=None):
    payload = summon_model.to_payload()
    response = summon_entity(**payload)

    assert_that(response.status_code).is_equal_to(summon_model.expected_code)

    if summon_model.should_exist_in_db:
        with check:
            assert_db_record_exists(db, 'table', 'entity_id', summon_model.entity_id)

    return {'success': True, 'errors': []}
```

## Pytest Features

- Fixtures: `db_connection`, `api_client`, `cleanup_test_entities`
- Markers: `@pytest.mark.integration`, `@pytest.mark.api`, `@pytest.mark.timeout(30)`
- Parametrize: `@pytest.mark.parametrize("scenario", scenarios, ids=scenario_ids)`
- Assertions: `assert_that()` (assertpy), `with check:` (pytest-check)
- Property testing: `@given()` (hypothesis)
- Repeat: `@pytest.mark.repeat(5)`
- Dependencies: `@pytest.mark.dependency(depends=["test_setup"])`
- Benchmarking: `benchmark(workflow, model, db)`

## Validation

- **pydantic** - Field validation, cross-field validation
- **jsonschema** - JSON schema validation
- **hypothesis** - Property-based testing strategies

## Running

```bash
pytest -n auto --html=reports/report.html --cov
pytest -m integration
pytest -m "smoke and critical"
```

---
**Update log:**
- 2026-02-26 22:18
