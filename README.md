# 🚀 Velocity - Databricks Agent Pipeline

A sophisticated multi-agent orchestration system built on Databricks, designed to automate product scaling, maintenance, customer engagement, and feedback management.

## 🏗️ Architecture Overview

This system implements a 5-agent pipeline that works together to streamline product development, scaling, and customer satisfaction:

### Agents

1. **📈 Scaling Agent** - Decides releases, identifies contribution opportunities, manages platform extensions
2. **🔧 Maintenance Agent** - Creates step-by-step guides, validates task clarity, runs rigorous tests
3. **💼 LinkedIn Post Creator Agent** - Generates content with customizable tone, length, and professionalism
4. **🏗️ Builder Agent** - Integrates with existing repos and tracks changes on main branch (non-automated)
5. **👥 Customer & Feedback Expert Agent** - Identifies target customers, collects feedback, coordinates with other agents

## 📁 Project Structure

```
velocity/
├── src/
│   ├── agents/              # Individual agent implementations
│   │   ├── scaling_agent.py
│   │   ├── maintenance_agent.py
│   │   ├── linkedin_agent.py
│   │   ├── feedback_agent.py
│   │   └── base_agent.py
│   ├── orchestration/       # Agent coordination & pipeline logic
│   │   ├── orchestrator.py
│   │   ├── workflow.py
│   │   └── event_handlers.py
│   ├── integrations/        # External integrations
│   │   ├── databricks_client.py
│   │   ├── github_integration.py
│   │   ├── linkedin_api.py
│   │   └── feedback_collector.py
│   └── __init__.py
├── tests/                   # Test suite
│   ├── test_agents/
│   ├── test_orchestration/
│   └── conftest.py
├── docs/                    # Documentation
│   ├── ARCHITECTURE.md
│   ├── AGENT_SPECS.md
│   ├── DEPLOYMENT.md
│   └── API.md
├── .github/                 # GitHub config
│   ├── copilot-instructions.md
│   └── workflows/
├── pyproject.toml           # Project metadata & dependencies
├── README.md                # This file
└── .env.example             # Environment variables template
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Databricks workspace with appropriate permissions
- Git (for Builder Agent integration)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/databricks-agent-pipeline
   cd databricks-agent-pipeline
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate     # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your Databricks credentials and API keys
   ```

## 📋 Agent Details

### 1. 📈 Scaling Agent
**Responsibilities:**
- Evaluate product maturity and readiness for release
- Identify contribution opportunities (co-development, partnerships)
- Propose platform extensions (Ubuntu, Windows, etc.)
- Track adoption metrics

**Input:** Release readiness metrics, feature completion status
**Output:** Release decisions, extension proposals, contribution opportunities

### 2. 🔧 Maintenance Agent
**Responsibilities:**
- Create comprehensive step-by-step maintenance guides
- Validate task clarity and completeness
- Execute rigorous tests on maintenance procedures
- Identify and document edge cases

**Input:** Maintenance tasks, test cases, documentation requests
**Output:** Clear guides, test reports, task validation results

### 3. 💼 LinkedIn Post Creator Agent
**Responsibilities:**
- Generate engaging LinkedIn content
- Customize tone (professional/friendly)
- Adjust post length (short/long-form)
- Maintain brand voice and messaging

**Attributes:**
- `tone`: professional | friendly | technical | engaging
- `length`: short | medium | long
- `audience`: developers | enterprises | general | technical

**Input:** Product updates, metrics, announcements
**Output:** Ready-to-post LinkedIn content

### 4. 🏗️ Builder Agent
**Responsibilities:**
- Track changes on main branch (manual trigger or webhook)
- Integrate with existing repository
- Log all significant changes for other agents
- Version tracking and release notes

**Integration:** GitHub webhook on main branch push
**Output:** Change logs, release notes, integration signals

### 5. 👥 Customer & Feedback Expert Agent
**Responsibilities:**
- Identify and segment target customer base
- Collect and analyze customer feedback
- Coordinate insights with Scaling, Maintenance, and Builder Agents
- Recommend product improvements

**Input:** Customer interactions, feedback surveys, usage data
**Output:** Customer insights, prioritized feedback, product recommendations

## 🔄 Workflow

```
🔗 GitHub Push (Builder)
    ↓
👥 Feedback Agent → 📈 Scaling Agent
    ↓
🔧 Maintenance Agent (tests & guides)
    ↓
💼 LinkedIn Agent (announcement)
    ↓
🔁 Customer Feedback Loop
```

## 🛠️ Development

### ✅ Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_agents/test_scaling_agent.py -v
```

### 🎨 Code Quality

```bash
# Format code
black src/ tests/

# Lint
flake8 src/ tests/

# Type check
mypy src/

# Sort imports
isort src/ tests/
```

### ▶️ Running the Pipeline

```bash
# Interactive pipeline execution
python -m src.orchestration.orchestrator

# Run with specific config
python -m src.orchestration.orchestrator --config=config.yaml
```

## 📚 Documentation

- [Architecture & Design](docs/ARCHITECTURE.md) - Deep dive into system design
- [Agent Specifications](docs/AGENT_SPECS.md) - Detailed agent behavior and interfaces
- [Deployment Guide](docs/DEPLOYMENT.md) - Production deployment instructions
- [API Reference](docs/API.md) - Complete API documentation

## � Configuration

See `.env.example` for all available configuration options:

```env
# Databricks
DATABRICKS_HOST=https://your-workspace.cloud.databricks.com
DATABRICKS_TOKEN=your-token

# GitHub
GITHUB_TOKEN=your-token
GITHUB_REPO=yourusername/your-repo

# LinkedIn
LINKEDIN_ACCESS_TOKEN=your-token

# Feedback Collection
FEEDBACK_API_ENDPOINT=https://api.example.com
```

## 🤝 Contributing

1. Create a feature branch
2. Make your changes and add tests
3. Ensure all tests pass and code is formatted
4. Submit a pull request

## � License

MIT License - see LICENSE file for details

## � Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review Agent Specs for expected behavior
