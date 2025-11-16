"""
Tests for scaling agent.
"""

import pytest
from src.agents import ScalingAgent, AgentInput, AgentStatus


@pytest.mark.asyncio
async def test_scaling_agent_initialization(scaling_agent):
    """Test ScalingAgent initialization."""
    assert scaling_agent.name == "ScalingAgent"
    assert scaling_agent.status == AgentStatus.IDLE


@pytest.mark.asyncio
async def test_scaling_agent_evaluate_release(scaling_agent):
    """Test release evaluation."""
    agent_input = AgentInput(
        task_type="evaluate_release",
        data={
            "feature_completion": 0.85,
            "critical_bugs": 2,
            "documentation_complete": True,
        },
    )

    output = await scaling_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "recommendations" in output.result


@pytest.mark.asyncio
async def test_scaling_agent_identify_opportunities(scaling_agent):
    """Test opportunity identification."""
    agent_input = AgentInput(
        task_type="identify_opportunities",
        data={"feature_requests": 100},
    )

    output = await scaling_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "co_development_opportunities" in output.result


@pytest.mark.asyncio
async def test_scaling_agent_propose_extensions(scaling_agent):
    """Test extension proposal."""
    agent_input = AgentInput(
        task_type="propose_extensions",
        data={"target_platforms": ["Windows", "Ubuntu"]},
    )

    output = await scaling_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "proposed_extensions" in output.result


@pytest.mark.asyncio
async def test_scaling_agent_analyze_adoption(scaling_agent):
    """Test adoption analysis."""
    agent_input = AgentInput(
        task_type="analyze_adoption",
        data={"time_period": "30_days"},
    )

    output = await scaling_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "total_users" in output.result


@pytest.mark.asyncio
async def test_scaling_agent_invalid_task(scaling_agent):
    """Test invalid task type."""
    agent_input = AgentInput(
        task_type="unknown_task",
        data={},
    )

    output = await scaling_agent.process(agent_input)

    assert output.status == AgentStatus.FAILED
    assert "Unknown task type" in output.error
