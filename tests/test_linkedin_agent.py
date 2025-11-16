"""
Tests for LinkedIn agent.
"""

import pytest
from src.agents import LinkedInAgent, AgentInput, AgentStatus
from src.agents.linkedin_agent import Tone, Length, Audience


@pytest.mark.asyncio
async def test_linkedin_agent_initialization(linkedin_agent):
    """Test LinkedInAgent initialization."""
    assert linkedin_agent.name == "LinkedInAgent"
    assert linkedin_agent.status == AgentStatus.IDLE


@pytest.mark.asyncio
async def test_linkedin_agent_create_post(linkedin_agent):
    """Test post creation."""
    agent_input = AgentInput(
        task_type="create_post",
        data={
            "topic": "New feature release",
            "tone": "engaging",
            "length": "medium",
            "audience": "developers",
        },
    )

    output = await linkedin_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "post" in output.result
    assert "hashtags" in output.result


@pytest.mark.asyncio
async def test_linkedin_agent_create_thread(linkedin_agent):
    """Test thread creation."""
    agent_input = AgentInput(
        task_type="create_thread",
        data={
            "topic": "Product journey",
            "tone": "professional",
        },
    )

    output = await linkedin_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "thread" in output.result
    assert len(output.result["thread"]) > 1


@pytest.mark.asyncio
async def test_linkedin_agent_get_post_ideas(linkedin_agent):
    """Test post idea generation."""
    agent_input = AgentInput(
        task_type="get_post_ideas",
        data={"focus": "product"},
    )

    output = await linkedin_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
    assert "post_ideas" in output.result


@pytest.mark.asyncio
async def test_linkedin_agent_tone_validation(linkedin_agent):
    """Test tone validation."""
    agent_input = AgentInput(
        task_type="create_post",
        data={
            "topic": "Release",
            "tone": "professional",  # Valid tone
            "length": "medium",
            "audience": "general",
        },
    )

    output = await linkedin_agent.process(agent_input)

    assert output.status == AgentStatus.COMPLETED
