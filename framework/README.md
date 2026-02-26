# Mjolnir - AI-Assisted Testing Framework

AI-assisted test code generation. Tester writes concepts. AI writes code.

## How To Use

### Step 1: Developer Setup (~1 day per service)
Developer updates framework for specific service or product:
- Fill endpoints documentation
- Configure connections to DB and other services
- Configure authorizations
- Document response codes
- Create basic test examples for AI reference
- Add this specific test project to tester's git space

### Step 2: Initial Setup
1. Pull repo from git
2. Run one-command setup script
   - Linux: `./setup.sh`
   - Windows: `setup.bat`
3. Open project in VS Code

### Step 3: Write Tests
1. Write scenario concepts in natural language
2. AI reads available endpoints, tests, examples, configurations
3. AI generates test matrices (functions) and scenarios (code)
4. Run tests on stage
5. Run tests on prod

**Key:** You write what to test. AI writes how to test.

---

## Project Structure

### Folders Layout
- `config/` - Configuration files (DB, API, services, environment)
- `functions/` - Developer-written functions (AI invokes these)
- `templates/` - Template files for scenarios and matrices
- `tests/scenarios/` - AI-generated scenario tests
- `tests/matrices/` - AI-generated matrix tests
- `utils/` - Helper utilities (DB connector, API client, etc.)
- `ai_agent/` - AI configuration and prompts

### File Locations
- Developer fills: `config/*.py`, `functions/*.py`
- AI writes: `tests/scenarios/*.py`, `tests/matrices/*.py`
- Templates: `templates/*.py`

---
**Update log:**
- 2026-02-26 22:18
