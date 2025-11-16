"""
Base agent class that all specialized agents inherit from.
Provides common functionality for agent lifecycle and communication.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4

import structlog

logger = structlog.get_logger(__name__)


class AgentStatus(str, Enum):
    """Agent execution status."""
    IDLE = "idle"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    ERROR = "error"


@dataclass
class AgentInput:
    """Standard input format for agent execution."""
    request_id: str = field(default_factory=lambda: str(uuid4()))
    task_type: str = ""
    data: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.utcnow)


@dataclass
class AgentOutput:
    """Standard output format for agent execution."""
    request_id: str
    agent_name: str
    status: AgentStatus
    result: Any = None
    error: Optional[str] = None
    execution_time_ms: float = 0.0
    timestamp: datetime = field(default_factory=datetime.utcnow)


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the pipeline.

    Provides:
    - Standardized input/output handling
    - Logging and monitoring
    - Status tracking
    - Error handling
    """

    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the agent.

        Args:
            name: Unique agent identifier
            config: Optional configuration dictionary
        """
        self.name = name
        self.config = config or {}
        self.status = AgentStatus.IDLE
        self.logger = structlog.get_logger(self.name)

    @abstractmethod
    async def execute(self, agent_input: AgentInput) -> AgentOutput:
        """
        Execute the agent's primary task.

        Must be implemented by subclasses.

        Args:
            agent_input: Standardized input object

        Returns:
            AgentOutput: Standardized output object
        """
        pass

    def validate_input(self, agent_input: AgentInput) -> bool:
        """
        Validate input before execution.
        Override in subclass for specific validation logic.

        Args:
            agent_input: Input to validate

        Returns:
            True if valid, False otherwise
        """
        if not agent_input.task_type:
            self.logger.warning("missing_task_type", request_id=agent_input.request_id)
            return False
        return True

    def _log_execution(self, agent_input: AgentInput, agent_output: AgentOutput) -> None:
        """Log agent execution details."""
        self.logger.info(
            "agent_execution_complete",
            request_id=agent_input.request_id,
            status=agent_output.status.value,
            execution_time_ms=agent_output.execution_time_ms,
        )

    async def process(self, agent_input: AgentInput) -> AgentOutput:
        """
        Main processing method with error handling and logging.

        Args:
            agent_input: Standardized input object

        Returns:
            AgentOutput: Standardized output object
        """
        import time
        start_time = time.time()

        try:
            self.logger.info("agent_execution_start", request_id=agent_input.request_id)

            # Validate input
            if not self.validate_input(agent_input):
                return AgentOutput(
                    request_id=agent_input.request_id,
                    agent_name=self.name,
                    status=AgentStatus.FAILED,
                    error="Input validation failed",
                    execution_time_ms=(time.time() - start_time) * 1000,
                )

            # Set status
            self.status = AgentStatus.PROCESSING

            # Execute
            output = await self.execute(agent_input)
            output.execution_time_ms = (time.time() - start_time) * 1000

            # Update status
            if output.status == AgentStatus.COMPLETED:
                self.status = AgentStatus.COMPLETED
            else:
                self.status = AgentStatus.FAILED

            # Log execution
            self._log_execution(agent_input, output)

            return output

        except Exception as e:
            self.status = AgentStatus.ERROR
            self.logger.exception(
                "agent_execution_error",
                request_id=agent_input.request_id,
                error=str(e),
            )

            return AgentOutput(
                request_id=agent_input.request_id,
                agent_name=self.name,
                status=AgentStatus.ERROR,
                error=f"{self.name} execution error: {str(e)}",
                execution_time_ms=(time.time() - start_time) * 1000,
            )
