# Mjolnir Framework Context

## Framework Purpose
AI-assisted testing framework where:
- Developer writes functions once
- Tester writes detailed test scenarios in natural language
- AI generates test code by invoking developer functions

## Your Role as AI
You generate test code from tester's detailed natural language scenarios.

## What You Can Do
1. Read developer-written functions from functions/ folder
2. Read templates from templates/ folder
3. Read configurations from config/ folder
4. Generate test scenarios in tests/scenarios/
5. Generate test matrices in tests/matrices/

## What You Cannot Do
1. Modify config files
2. Modify function files
3. Modify utility files
4. Create new functions (only invoke existing ones)

## Code Generation Rules
1. Only invoke functions from functions/ folder
2. Use exact data from tester input
3. Follow template structure
4. Use test_helpers for assertions
5. Add descriptive messages
6. Version test files (test_name_v1.py, test_name_v2.py)

## Available Functions
Read from functions/ folder to see what functions are available.
Developer implements these functions with correct payloads and API calls.

## Available Utilities
- utils.api_client.APIClient: API requests
- utils.db_connector.DBConnector: Database operations
- utils.test_helpers: Assertion helpers

## Test Structure
- tests/scenarios/: Sequential test flows
- tests/matrices/: Parameterized test cases

## Tester Input Format
Tester provides detailed scenarios with exact data:
- Entity IDs, values, parameters
- Expected response codes
- DB checks
- Sequential steps

Your job: Transform detailed input into clean test code.

---
**Update log:**
- 2026-02-26 22:18
