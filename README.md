# Zoo Tour Guide — AI Agent with FastMCP & Google ADK

A modular AI tour guide agent built with **Google Agent Development Kit (ADK)** and **Gemini 3.5 Flash-Lite**, connected to a custom **FastMCP** server over Streamable HTTP.

## Architecture
- `server.py`: FastMCP server exposing the `get_animal_details` tool on port `8080`.
- `zoo_guide_agent/`: ADK `LlmAgent` connected via `McpToolset` and served through the ADK Web UI on port `8000`.

## Quickstart
1. Install dependencies:
   ```bash
   pip install -r requirements.txt