# Config

Centralized configuration using singleton pattern. `.env` loaded once and cached.

## Files

- `environment.py` - Singleton config, loads .env once
- `db_config.py` - DB connector, lazy connection on first query
- `api_config.py` - API config, auto-selects stage/prod

## Usage

```python
from config.environment import get_env_config, is_stage, is_prod
from config.db_config import DBConfig
from config.api_config import APIConfig

# Environment
env = get_env_config()
if is_stage():
    print("Stage environment")

# Database (auto-connects on first query)
db = DBConfig()
result = db.execute_query("SELECT * FROM table")
db.disconnect()

# API (auto-selects stage/prod)
api = APIConfig()
endpoint = api.get_endpoint('summon_entity')
```

## Environment Variables

```bash
ENVIRONMENT=stage  # or 'prod'

# Database
DB_HOST=localhost
DB_PORT=5432
DB_USER=user
DB_PASSWORD=pass
DB_NAME=db

# API Stage
API_STAGE_BASE_URL=https://stage-api.example.com
API_STAGE_KEY=stage_key

# API Prod
API_PROD_BASE_URL=https://api.example.com
API_PROD_KEY=prod_key
```

Auto-selects URLs and auth based on ENVIRONMENT value.

---
**Update log:**
- 2026-02-26 22:18
