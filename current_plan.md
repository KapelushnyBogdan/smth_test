# Mjolnir - Current Plan

## Deadline
Thursday

## Goal
Build AI-assisted testing framework to save time by automating test code generation.

## Problem
Testing team does manual testing on legacy code (20+ years old). Testing is bottleneck. Cannot automate what to test, only how to write test code.

## Solution
AI-assisted framework where tester writes scenario concepts and AI generates test code.

## What We Plan to Build
1. Framework template ready for any service
2. Framework documentation with step-by-step explanation of how to update framework for certain project testing
3. Overall documentation for non-technical users with easy step-by-step guide on how to work with framework
4. Automated setup script
5. AI integration for concept-to-code generation
6. Demo and 10-minute presentation to show it works on meeting review

## Key Workflow

**Developer Setup** (~1 day per service)
Fill endpoints, DB connections, services, authorizations, response codes, basic test examples.

**Tester Usage**
Pull framework → Initialize → Write scenario concepts → AI writes test matrices (functions) and scenarios (code).

## Deliverable
1. Working framework template
2. Developer setup guide (step-by-step for updating framework per service)
3. Tester usage guide (step-by-step for non-technical users)
4. One-command setup script
5. AI integration configured and working
6. Demo showing full workflow (developer setup + tester usage)
7. 10-minute presentation for Thursday meeting

## Status
✅ Framework Implementation Complete

**Completed:**
1. ✅ Framework template (complete folder structure)
2. ✅ Configuration system (singleton pattern, environment-aware)
3. ✅ Template system (models, scenarios, matrices with Pydantic + Pytest)
4. ✅ Pytest integration (all plugins: xdist, cov, timeout, mock, repeat, check, dependency, ordering, benchmark, hypothesis, assertpy)
5. ✅ Validation libraries (pydantic, jsonschema, cerberus, marshmallow)
6. ✅ Developer templates (entity_functions.py, db_check_functions.py)
7. ✅ Documentation (concise README files in all framework folders)

**Remaining:**
- [ ] Developer setup guide (step-by-step for updating framework per service)
- [ ] Tester usage guide (step-by-step for non-technical users)
- [ ] One-command setup script
- [ ] AI integration configured and working
- [ ] Demo showing full workflow
- [ ] 10-minute presentation for Thursday meeting

**Next Steps:**
- Test framework with real service
- Create developer setup guide
- Create tester usage guide
- Build automated setup script
- Integrate AI agent for scenario → code generation

### History
- 2026-02-20, 1h - Problem analysis, solution approach definition
- 2026-02-20, 1h - Workflow documentation, roles separation
- 2026-02-20, 0.5h - Documentation structure organized (README, current_plan, yggdrasil_design_architecture)
- 2026-02-20, 0.5h - Project structure design, Norwegian mythology theme, detailed scenario specification
- 2026-02-20, 0.25h - Planning phase completed, session logged
- 2026-02-20, 3.5h - Framework implementation (config system, templates, pytest integration, validation, documentation)
  - Created 31 files across config/, functions/, templates/, tests/, utils/, ai_agent/
  - Singleton config with environment awareness (stage/prod auto-selection)
  - Pydantic models with validation (Field, @field_validator, @model_validator, JSON schema)
  - Complete pytest ecosystem (fixtures, markers, parametrize, hypothesis, assertpy, pytest-check)
  - Template system: models → scenarios → matrices
  - Documentation cleanup (concise READMEs)

---
**Update log:**
- 2026-02-26 22:18
