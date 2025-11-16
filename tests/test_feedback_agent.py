"""
Tests for feedback agent.
"""

import pytest
from src.agents import FeedbackAgent, AgentInput, AgentStatus


@pytest.mark.asyncio
async def test_feedback_agent_initialization(feedback_agent):
    """Test FeedbackAgent initialization."""
    assert feedback_agent.name == "FeedbackAgent"
    assert feedback_agent.status == AgentStatus.IDLE


@pytest.mark.asyncio
async def test_feedback_agent_identify_customers(feedback_agent):
    """Test customer identification."""
    agent_input = AgentInput(
        task_type="identify_customers",
        data={"market_analysis": True},
    )

    output = await feedback_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "primary_segments" in output.result


@pytest.mark.asyncio
async def test_feedback_agent_collect_feedback(feedback_agent):
    """Test feedback collection."""
    agent_input = AgentInput(
        task_type="collect_feedback",
        data={"channels": ["survey", "interview"]},
    )

    output = await feedback_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "feedback_collected" in output.result


@pytest.mark.asyncio
async def test_feedback_agent_analyze_feedback(feedback_agent):
    """Test feedback analysis."""
    agent_input = AgentInput(
        task_type="analyze_feedback",
        data={"feedback_count": 100},
    )

    output = await feedback_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "analysis" in output.result


@pytest.mark.asyncio
async def test_feedback_agent_recommend_improvements(feedback_agent):
    """Test improvement recommendations."""
    agent_input = AgentInput(
        task_type="recommend_improvements",
        data={"feedback_analysis": {}},
    )

    output = await feedback_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "recommendations" in output.result


@pytest.mark.asyncio
async def test_feedback_agent_track_satisfaction(feedback_agent):
    """Test satisfaction tracking."""
    agent_input = AgentInput(
        task_type="track_satisfaction",
        data={"period": "monthly"},
    )

    output = await feedback_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "nps" in output.result
    assert "csat" in output.result
