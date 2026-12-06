# ConvoGen – AI Conversational Agent

## Overview
ConvoGen is an AI-powered conversational backend application developed using Python, LangChain, and FastAPI. It integrates LLM APIs to process user queries, invoke relevant tools, and generate structured responses.

## Features
- LLM API integration using Claude/OpenAI.
- Dynamic tool invocation through function calling.
- Structured JSON response generation.
- Pydantic-based input and output validation.
- REST API integration using FastAPI.

## Tech Stack
- Python
- LangChain
- FastAPI
- Claude/OpenAI APIs
- Pydantic
- REST APIs

## Project Structure
- `main.py` – FastAPI application.
- `agent.py` – Agent and LLM integration.
- `tools.py` – Tool implementations.
- `schemas.py` – Pydantic validation models.

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure your API key using environment variables.
5. Start the FastAPI application.

## Learning Outcomes
- LLM API integration.
- Function calling and tool invocation.
- Backend API development.
- Structured data validation.
