# Automated Tests Layout - Technical Details
- yggdrasil (world tree - structure)
## Problem Statement

### Current Situation
- Testing team does manual testing
- Product is very old legacy code (20+ years)
- Interconnections very difficult, hard to know everything
- Testing flow: DB → Backend → Platform via API requests
- Manual steps: logic validation, response codes check, DB validation
- Testing is bottleneck

### Key Insight
Cannot automate what to test (tester expertise), but can automate how to write test code (AI).

## Solution Approach

AI-assisted framework where tester writes detailed scenarios with exact data and AI generates test code with detailed payloads.

**Roles:**
- Developer: One-time setup per service (~1 day) - endpoints, connections, response codes, basic test examples
- Tester: Write very detailed scenarios with exact data (ID, IBAN, comment, KYC type, etc.)
- AI: Transform detailed scenarios into very detailed payloads and test code

## Example Test Creation

**AI reads:**
- Developer-written functions
- Available test templates
- Connection configurations
- Function examples

**Tester writes:**
"Create test matrix function for entity summoning endpoint"

**AI creates:** Test matrix function code

**Tester writes detailed scenario in one prompt:**
"Summon entity with ID: valkyrie_001, realm: asgard, attribute: 'strength', type: warrior, check in API that status is summoned, check in DB valhalla_table that entry exists. Then banish entity with ID: valkyrie_001, check in API that status is banished, check in DB that entry removed from valhalla_table. Then summon entity with ID: valkyrie_002, same name 'Brynhildr' but different realm: midgard, expect error code 409. Then test with invalid realm: 'INVALID_REALM', expect error code 400."

**AI generates:** Complete scenario code with very detailed payloads for entire test flow

## Project Structure

### Proposed Layout
```
ai-testing-framework/
├── setup.sh (Linux)
├── setup.bat (Windows)
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── README.md
├── .env.template
├── config/
│   ├── db_config.py (developer fills connection strings, tests connection)
│   ├── api_config.py (developer fills endpoints, tests connection)
│   ├── services_config.py (developer fills service links)
│   ├── environment.py (stage or prod setting)
│   └── ai_config.py
├── functions/ (developer writes here)
│   ├── entity_functions.py (e.g., summon_entity(), check_entity(), banish_entity())
│   ├── entity_action_functions.py
│   ├── validation_functions.py
│   └── db_check_functions.py (e.g., check_valhalla_table())
├── templates/
│   ├── scenario_template.py
│   └── matrix_function_template.py
├── tests/ (AI writes here)
│   ├── scenarios/
│   │   ├── test_entity_workflow_v1.py
│   │   ├── test_entity_workflow_v2.py
│   │   └── ...
│   └── matrices/
│       ├── test_action_matrix_v1.py
│       └── ...
├── utils/
│   ├── db_connector.py
│   ├── api_client.py
│   └── test_helpers.py
├── ai_agent/
│   ├── prompts/
│   ├── context/
│   └── permissions.yaml (read/write rules)
└── .vscode/ (keep for now, might use later)
    ├── settings.json
    └── extensions.json
```

**Key Points:**
- Developer writes real code (functions, configs) and tests connections
- Payloads specified in code, developer verifies API expects them
- AI invokes developer-written functions (does not create functions)
- Stage and prod tests identical, environment set in config
- Test versioning: test_smth_v1.py, test_smth_v2.py

## Implementation Tasks

### 1. Project Structure
- Create folder structure
- Template files: scenario_template.py, matrix_function_template.py
- File organization

### 2. Configuration Templates
Empty templates for developer to fill and test:
- DB connection strings (developer tests connection)
- API endpoints (developer tests connection)
- Service connections
- Environment settings (stage/prod)

### 3. Function Templates
Empty function files for developer to write and test:
- Entity functions (summon_entity, check_entity, banish_entity)
- Entity action functions
- Validation functions
- DB check functions
- Developer writes functions with correct payloads and tests them

### 4. Setup Automation
- One-command setup script for Linux and Windows
- Install dependencies, create/activate env, test connections, configure AI
- Environment management
- Connection testing utilities

### 5. AI Integration
- Claude AI setup
- Read permissions: developer-written functions, configurations, templates
- Write permissions: test scenarios and matrices (invoke developer functions)
- Prompt templates: scenario generation (invoke functions), matrix generation (invoke functions)
- Detailed data → Function invocation logic

### 6. Demo & Presentation
- Framework creation
- Demo: Developer writes functions and tests connections
- Demo: Tester writes detailed scenarios → AI creates code invoking functions
- Presentation for Thursday

---
**Update log:**
- 2026-02-26 22:18
