"""
Tests for maintenance agent.
"""

import pytest
from src.agents import MaintenanceAgent, AgentInput, AgentStatus


@pytest.mark.asyncio
async def test_maintenance_agent_initialization(maintenance_agent):
    """Test MaintenanceAgent initialization."""
    assert maintenance_agent.name == "MaintenanceAgent"
    assert maintenance_agent.status == AgentStatus.IDLE


@pytest.mark.asyncio
async def test_maintenance_agent_create_guide(maintenance_agent):
    """Test guide creation."""
    agent_input = AgentInput(
        task_type="create_guide",
        data={"task": "Database migration"},
    )

    output = await maintenance_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "steps" in output.result


@pytest.mark.asyncio
async def test_maintenance_agent_validate_tasks(maintenance_agent):
    """Test task validation."""
    agent_input = AgentInput(
        task_type="validate_tasks",
        data={"tasks": []},
    )

    output = await maintenance_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "unclear_tasks" in output.result


@pytest.mark.asyncio
async def test_maintenance_agent_run_tests(maintenance_agent):
    """Test test execution."""
    agent_input = AgentInput(
        task_type="run_tests",
        data={"test_suite": "full"},
    )

    output = await maintenance_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "test_results" in output.result


@pytest.mark.asyncio
async def test_maintenance_agent_document_issues(maintenance_agent):
    """Test issue documentation."""
    agent_input = AgentInput(
        task_type="document_issues",
        data={"issue_count": 5},
    )

    output = await maintenance_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "known_issues" in output.result
