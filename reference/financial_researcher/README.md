# Financial Researcher — Multi-Agent AI System

A multi-agent financial research workflow built using CrewAI as part of Ed Donner's Agentic AI coursework.

## Overview

The Financial Researcher project demonstrates how multiple specialized AI agents can collaborate to conduct research, analyze information, and generate structured financial research reports.

## Multi-Agent Workflow

The system uses specialized agents with distinct responsibilities:

- **Researcher:** Gathers relevant information and performs research.
- **Analyst:** Examines the collected information and identifies insights.
- **Reporting:** Organizes findings into a structured research report.

*Refer to the original agent and task configurations for the exact roles and responsibilities.*

## Technologies

- Python
- CrewAI
- Large Language Models (LLMs)
- YAML
- Gemini API (development configuration, where applicable)

## Project Structure

- `src/`: Application source code
- `config/agents.yaml`: Agent configurations
- `config/tasks.yaml`: Task definitions
- `crew.py`: Crew orchestration
- `main.py`: Application entry point

## Running the Project

1. Install the required dependencies.
2. Configure the required API credentials in a local `.env` file.
3. Navigate to the project directory.
4. Run:

```bash
crewai run
```

Check the project configuration for the exact provider and required environment variables.

## Learning Outcomes

- Understanding multi-agent collaboration
- Defining specialized agent roles
- Configuring tasks and workflows
- Coordinating research and analysis
- Generating structured reports

## Attribution

Based on the Financial Researcher reference implementation from [Ed Donner's Agentic AI course repository](https://github.com/ed-donner/agents/tree/main/3_crewai/reference/financial_researcher).

This documentation describes the coursework reference implementation and does not imply that every component was independently developed.