"""
Test configuration and fixtures.
"""

import pytest
from typing import Dict, Any

from src.agents import (
    BaseAgent,
    AgentInput,
    AgentOutput,
    AgentStatus,
    ScalingAgent,
    MaintenanceAgent,
    LinkedInAgent,
    FeedbackAgent,
)


@pytest.fixture
def scaling_agent():
    """Provide a ScalingAgent instance."""
    return ScalingAgent()


@pytest.fixture
def maintenance_agent():
    """Provide a MaintenanceAgent instance."""
    return MaintenanceAgent()


@pytest.fixture
def linkedin_agent():
    """Provide a LinkedInAgent instance."""
    return LinkedInAgent()


@pytest.fixture
def feedback_agent():
    """Provide a FeedbackAgent instance."""
    return FeedbackAgent()


@pytest.fixture
def sample_agent_input():
    """Provide a sample AgentInput."""
    return AgentInput(
        task_type="test_task",
        data={"key": "value"},
        metadata={"source": "test"},
    )


@pytest.fixture
def sample_agent_output():
    """Provide a sample AgentOutput."""
    return AgentOutput(
        request_id="test-request-123",
        agent_name="TestAgent",
        status=AgentStatus.COMPLETED,
        result={"test": "result"},
    )
