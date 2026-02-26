"""
Models Template
Model classes with comprehensive validation using Pydantic, JSON Schema, etc.

Each model:
- Uses Pydantic for type validation
- Includes field validators
- Has JSON schema for additional validation
- Contains expected response codes and DB checks
- Has to_payload() method
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, field_validator, model_validator
import jsonschema


# ==================== Pydantic Models with Validation ====================

class EntitySummonModel(BaseModel):
    """
    Model for entity summoning endpoint with validation

    Validates:
    - entity_id format and length
    - realm must be valid
    - attribute not empty
    - entity_type from allowed list
    - power_level range
    """
    entity_id: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Unique entity identifier",
        examples=["valkyrie_001", "entity_test_001"]
    )
    realm: str = Field(
        ...,
        pattern="^(asgard|midgard|valhalla)$",
        description="Entity realm"
    )
    attribute: str = Field(
        ...,
        min_length=1,
        description="Entity attribute"
    )
    entity_type: str = Field(
        ...,
        pattern="^(warrior|mage|rogue)$",
        description="Entity type"
    )
    power_level: int = Field(
        default=1,
        ge=1,
        le=100,
        description="Power level between 1 and 100"
    )

    # Test expectations
    expected_code: int = Field(default=201, ge=100, le=599)
    should_exist_in_db: bool = True

    @field_validator('entity_id')
    @classmethod
    def validate_entity_id(cls, v: str) -> str:
        """Validate entity_id format"""
        if not (v.startswith('entity_') or v.startswith('valkyrie_') or v.startswith('test_')):
            raise ValueError('entity_id must start with entity_, valkyrie_, or test_')
        return v

    @field_validator('attribute')
    @classmethod
    def validate_attribute(cls, v: str) -> str:
        """Validate attribute not empty and lowercase"""
        if not v.strip():
            raise ValueError('attribute cannot be empty')
        return v.lower()

    @model_validator(mode='after')
    def validate_warrior_strength(self):
        """Cross-field validation: warriors should have high power"""
        if self.entity_type == 'warrior' and self.power_level < 30:
            raise ValueError('Warriors must have power_level >= 30')
        return self

    def to_payload(self) -> Dict[str, Any]:
        """Convert model to API payload"""
        return {
            'id': self.entity_id,
            'realm': self.realm,
            'attribute': self.attribute,
            'type': self.entity_type,
            'power_level': self.power_level
        }

    @property
    def json_schema(self) -> Dict:
        """JSON schema for additional validation"""
        return {
            "type": "object",
            "properties": {
                "id": {"type": "string", "minLength": 1, "maxLength": 50},
                "realm": {"type": "string", "enum": ["asgard", "midgard", "valhalla"]},
                "attribute": {"type": "string", "minLength": 1},
                "type": {"type": "string", "enum": ["warrior", "mage", "rogue"]},
                "power_level": {"type": "integer", "minimum": 1, "maximum": 100}
            },
            "required": ["id", "realm", "type"]
        }

    def validate_json_schema(self):
        """Validate payload against JSON schema"""
        jsonschema.validate(instance=self.to_payload(), schema=self.json_schema)

    class Config:
        validate_assignment = True
        str_strip_whitespace = True
        json_schema_extra = {
            "examples": [
                {
                    "entity_id": "valkyrie_001",
                    "realm": "asgard",
                    "attribute": "strength",
                    "entity_type": "warrior",
                    "power_level": 75
                }
            ]
        }


class EntityBanishModel(BaseModel):
    """Model for entity banishment with validation"""
    entity_id: str = Field(..., min_length=1, max_length=50)
    reason: Optional[str] = Field(None, max_length=200, description="Banishment reason")

    # Test expectations
    expected_code: int = Field(default=200, ge=100, le=599)
    should_not_exist_in_db: bool = True

    @field_validator('entity_id')
    @classmethod
    def validate_entity_id(cls, v: str) -> str:
        """Validate entity_id format"""
        if not v.strip():
            raise ValueError('entity_id cannot be empty')
        return v

    def to_payload(self) -> Dict[str, Any]:
        """Convert model to API payload"""
        payload = {'id': self.entity_id}
        if self.reason:
            payload['reason'] = self.reason
        return payload

    class Config:
        validate_assignment = True


class EntityCheckModel(BaseModel):
    """Model for entity status check with validation"""
    entity_id: str = Field(..., min_length=1, max_length=50)
    expected_status: str = Field(..., pattern="^(summoned|banished|active|inactive)$")
    expected_code: int = Field(default=200, ge=100, le=599)

    def to_payload(self) -> Dict[str, Any]:
        """Convert model to API payload"""
        return {'id': self.entity_id}

    class Config:
        validate_assignment = True


class EntityUpdateModel(BaseModel):
    """Model for entity update with optional fields"""
    entity_id: str = Field(..., min_length=1, max_length=50)
    attribute: Optional[str] = Field(None, min_length=1)
    realm: Optional[str] = Field(None, pattern="^(asgard|midgard|valhalla)$")
    power_level: Optional[int] = Field(None, ge=1, le=100)

    expected_code: int = Field(default=200, ge=100, le=599)

    @model_validator(mode='after')
    def at_least_one_field(self):
        """Validate at least one field to update"""
        if not any([self.attribute, self.realm, self.power_level]):
            raise ValueError('At least one field must be provided for update')
        return self

    def to_payload(self) -> Dict[str, Any]:
        """Convert model to API payload (only non-None fields)"""
        payload = {'id': self.entity_id}
        if self.attribute is not None:
            payload['attribute'] = self.attribute
        if self.realm is not None:
            payload['realm'] = self.realm
        if self.power_level is not None:
            payload['power_level'] = self.power_level
        return payload

    class Config:
        validate_assignment = True


# ==================== Batch Operations Model ====================

class EntityBatchSummonModel(BaseModel):
    """Model for batch entity summoning"""
    entities: List[EntitySummonModel] = Field(..., min_length=1, max_length=100)
    expected_code: int = Field(default=201, ge=100, le=599)

    @field_validator('entities')
    @classmethod
    def validate_unique_ids(cls, v: List[EntitySummonModel]) -> List[EntitySummonModel]:
        """Validate all entity IDs are unique"""
        ids = [entity.entity_id for entity in v]
        if len(ids) != len(set(ids)):
            raise ValueError('All entity IDs must be unique')
        return v

    def to_payload(self) -> Dict[str, Any]:
        """Convert model to API payload"""
        return {
            'entities': [entity.to_payload() for entity in self.entities]
        }

    class Config:
        validate_assignment = True


# ==================== Error Models ====================

class ErrorResponseModel(BaseModel):
    """Model for expected error responses"""
    error_code: str = Field(..., min_length=1)
    error_message: str = Field(..., min_length=1)
    expected_http_code: int = Field(..., ge=400, le=599)

    class Config:
        validate_assignment = True


# Developer: Add more model classes as needed
# Each model describes one endpoint's payload with full validation
# Use Pydantic validators for complex rules
# Include JSON schema for additional validation

# ---
# Update log:
# - 2026-02-26 22:18
