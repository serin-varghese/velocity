# Databricks Agent Pipeline - Copilot Instructions

## Project Overview
A multi-agent orchestration system built on Databricks for automating product scaling, maintenance, customer engagement, and feedback management.

## Technology Stack
- **Language:** Python 3.10+
- **Core Framework:** Databricks SDK
- **Configuration:** Pydantic, YAML
- **Testing:** pytest
- **Logging:** structlog

## Project Structure
- `src/agents/` - Individual agent implementations
- `src/orchestration/` - Agent coordination and pipeline logic
- `src/integrations/` - External API integrations (Databricks, GitHub, LinkedIn)
- `tests/` - Test suite
- `docs/` - Architecture and API documentation

## Key Design Patterns
1. Base Agent class - All agents inherit from abstract base
2. Event-driven orchestration - Agents communicate through events
3. Dependency injection - Configurable external services
4. Async-first - Support for concurrent agent execution

## Development Guidelines
- Follow PEP 8 with black formatter (100 char line length)
- Use type hints throughout (mypy validation)
- Write tests for all new features
- Document public APIs with docstrings
- Use structlog for structured logging

## Common Tasks
- **Add new agent:** Create class inheriting from BaseAgent in `src/agents/`
- **Add integration:** Implement in `src/integrations/` with dependency injection
- **Update workflow:** Modify `src/orchestration/workflow.py`
- **Run tests:** `pytest tests/` with coverage reporting

## Integration Points
- **Databricks:** Direct workspace execution, job scheduling
- **GitHub:** Webhook on main branch push (Builder Agent trigger)
- **LinkedIn:** API for content posting
- **Feedback:** Custom API endpoint or database

## Deployment
- Development: Local execution with `.env` configuration
- Staging: Databricks job cluster
- Production: Databricks all-purpose cluster with monitoring
