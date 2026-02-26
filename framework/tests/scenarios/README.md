# Scenarios

Filled model instances with test data.

## Structure

- `models/` - Pydantic model class definitions
- Data files - Filled model instances

One model per request in workflow.

## Example

```python
from templates.models_template import EntitySummonModel, EntityBanishModel

# Single request scenario
scenario_valid = {
    'description': 'Valid summoning',
    'summon': EntitySummonModel(
        entity_id='valkyrie_001',
        realm='asgard',
        power_level=75,
        expected_code=201
    )
}

# Multi-request workflow
scenario_lifecycle = {
    'description': 'Full lifecycle',
    'summon': EntitySummonModel(...),
    'check': EntityCheckModel(...),
    'banish': EntityBanishModel(...)
}

# Collections for pytest.mark.parametrize
parametrize_scenarios = [
    (scenario_valid, "valid_case"),
    (scenario_lifecycle, "full_workflow"),
]
```

Import models, create instances with exact test data, group into collections.

---
**Update log:**
- 2026-02-26 22:18
