# Matrices

Workflow functions. Define test logic: API calls → verify → DB checks → cleanup.

## Naming

`<feature>_workflow_v<version>.py`

## Structure

```python
@pytest.mark.integration
@pytest.mark.timeout(30)
def entity_summoning_workflow(summon_model, db=None):
    # Get payload from model
    payload = summon_model.to_payload()
    response = summon_entity(**payload)

    # Assertions
    assert_that(response.status_code).is_equal_to(summon_model.expected_code)

    # DB check
    if summon_model.should_exist_in_db:
        assert_db_record_exists(db, 'table', 'entity_id', summon_model.entity_id)

    return {'success': True, 'errors': []}
```

Accepts model instances, executes workflow steps, returns results.

---
**Update log:**
- 2026-02-26 22:18
