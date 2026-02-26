# Models

Pydantic model classes describing endpoint payloads.

## Structure

```python
from pydantic import BaseModel, Field, field_validator

class EntitySummonModel(BaseModel):
    entity_id: str = Field(..., min_length=1, max_length=50)
    realm: str = Field(..., pattern="^(asgard|midgard|valhalla)$")
    power_level: int = Field(ge=1, le=100)

    expected_code: int = Field(default=201)
    should_exist_in_db: bool = True

    @field_validator('entity_id')
    @classmethod
    def validate_entity_id(cls, v: str) -> str:
        if not v.startswith('entity_'):
            raise ValueError('Must start with entity_')
        return v

    def to_payload(self) -> dict:
        return {'id': self.entity_id, 'realm': self.realm}
```

## Requirements

- Pydantic validation with Field constraints
- `to_payload()` method
- Expected response code
- DB check expectations

One file per feature. Models reused across scenarios.

---
**Update log:**
- 2026-02-26 22:18
