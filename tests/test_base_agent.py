"""
Tests for base agent functionality.
"""

import pytest
from src.agents import BaseAgent, AgentInput, AgentOutput, AgentStatus


class TestAgent(BaseAgent):
    """Test implementation of BaseAgent."""

    async def execute(self, agent_input: AgentInput) -> AgentOutput:
        """Simple test implementation."""
        return AgentOutput(
            request_id=agent_input.request_id,
            agent_name=self.name,
            status=AgentStatus.COMPLETED,
            result={"test": "success"},
        )


@pytest.mark.asyncio
async def test_agent_initialization():
    """Test agent can be initialized."""
    agent = TestAgent(name="TestAgent")
    assert agent.name == "TestAgent"
    assert agent.status == AgentStatus.IDLE


@pytest.mark.asyncio
async def test_agent_process():
    """Test agent process method."""
    agent = TestAgent(name="TestAgent")
    agent_input = AgentInput(task_type="test")

    output = await agent.process(agent_input)

    assert output.agent_name == "TestAgent"
    assert output.status == AgentStatus.COMPLETED
    assert output.result == {"test": "success"}


@pytest.mark.asyncio
async def test_agent_input_validation():
    """Test input validation."""
    agent = TestAgent(name="TestAgent")
    agent_input = AgentInput(task_type="")  # Invalid: empty task_type

    output = await agent.process(agent_input)

    assert output.status == AgentStatus.FAILED
    assert "Input validation failed" in output.error
