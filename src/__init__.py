"""
Main package initialization.
"""

from .agents import (
    BaseAgent,
    AgentInput,
    AgentOutput,
    AgentStatus,
    ScalingAgent,
    MaintenanceAgent,
    LinkedInAgent,
    FeedbackAgent,
)

__version__ = "0.0.1"
__all__ = [
    "BaseAgent",
    "AgentInput",
    "AgentOutput",
    "AgentStatus",
    "ScalingAgent",
    "MaintenanceAgent",
    "LinkedInAgent",
    "FeedbackAgent",
]
