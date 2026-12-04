# Engineering Team AI — Multi-Agent Software Engineering

A collaborative multi-agent software engineering workflow built using CrewAI as part of Ed Donner's Agentic AI coursework.

## Overview

The Engineering Team project demonstrates how multiple specialized AI agents can collaborate to design, implement, build, and test software applications.

Instead of relying on a single AI agent, the system distributes engineering responsibilities across specialized agents.

## Agent Architecture

### 1. Engineering Lead
- Analyzes high-level software requirements.
- Designs the overall system architecture.
- Defines modules, classes, and function signatures.
- Delegates implementation tasks to specialized engineers.

### 2. Backend Engineer
- Implements backend Python functionality.
- Develops code according to the engineering design.
- Uses sandbox tools to write and check code.

### 3. Frontend Engineer
- Develops a Gradio-based user interface.
- Integrates the frontend with backend functionality.
- Validates that the interface can be constructed.

### 4. Test Engineer
- Writes unit tests using Python's unittest framework.
- Tests backend functionality.
- Identifies and fixes defects.

## Workflow

1. Receive high-level software requirements.
2. Engineering Lead prepares the system design.
3. Backend Engineer implements the backend.
4. Frontend Engineer builds the Gradio interface.
5. Test Engineer writes and executes unit tests.
6. The team validates the resulting application.

## Technologies

- Python
- CrewAI
- Large Language Models (LLMs)
- Gradio
- YAML
- UV package manager
- Docker and sandboxed execution workflows

## Project Structure

- `src/engineering_team/config/agents.yaml`: Agent definitions.
- `src/engineering_team/config/tasks.yaml`: Task configurations.
- `src/engineering_team/crew.py`: Crew orchestration.
- `src/engineering_team/main.py`: Application entry point.

## Running the Project

1. Install the required dependencies.
2. Ensure Docker is running if required by the configured execution workflow.
3. Configure the required LLM provider credentials.
4. Navigate to the project directory.
5. Run:

```bash
crewai run
```

## Learning Outcomes

- Multi-agent task delegation.
- Software architecture and system design.
- Coordinating specialized AI agents.
- Backend and frontend development workflows.
- Automated testing and validation.
- Collaborative software engineering using autonomous agents.

## Attribution

Based on the Engineering Team reference implementation from [Ed Donner's Agentic AI course repository](https://github.com/ed-donner/agents/tree/main/3_crewai/reference/engineering_team).

This documentation describes the coursework reference implementation and its architecture.