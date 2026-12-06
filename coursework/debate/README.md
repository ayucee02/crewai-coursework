# Debate System — Multi-Agent AI Workflow

A multi-agent debate system developed using CrewAI as part of Ed Donner's Agentic AI coursework.

## Overview

This project explores how AI agents can simulate structured debates by presenting opposing arguments and evaluating their strengths to reach a final decision.

## Screenshots

### Debate Arena
![Debate Arena](screenshots/debate-home.png)

### AI-Generated Arguments
![Debate Arguments](screenshots/debate-arguments.png)

### Judge's Final Verdict
![Final Verdict](screenshots/debate-verdict.png)

## Agent Architecture

The system consists of two specialized agent roles:

### 1. Debater
- Generates arguments in favor of a given motion.
- Generates arguments opposing the same motion.
- Produces concise and persuasive arguments.

### 2. Judge
- Reviews the arguments presented.
- Evaluates the strength of each position.
- Determines which side presents the more convincing case.

## Workflow

1. A debate motion is provided as input.
2. The debater generates an argument supporting the motion.
3. The debater generates an opposing argument.
4. The judge evaluates both arguments.
5. A final decision is generated with an explanation.

## Technologies

- Python
- CrewAI
- Large Language Models (LLMs)
- YAML
- UV package manager

## Project Structure

- `src/debate/config/agents.yaml`: Agent roles and configurations.
- `src/debate/config/tasks.yaml`: Debate task definitions.
- `src/debate/crew.py`: Crew orchestration.
- `src/debate/main.py`: Application entry point.

## Running the Project

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd debate

## Learning Outcomes

- Designing role-based AI agents.
- Creating opposing arguments using LLMs.
- Managing task dependencies.
- Evaluating AI-generated arguments.
- Building structured multi-agent workflows.

## Attribution

Based on the Debate reference implementation from [Ed Donner's Agentic AI course repository](https://github.com/ed-donner/agents/tree/main/3_crewai/reference/debate).

This documentation describes the original coursework implementation and its architecture.