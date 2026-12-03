import os
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://127.0.0.1:8080/mcp")

root_agent = LlmAgent(
    model="gemini-3.5-flash-lite",
    name="zoo_guide_agent",
    instruction=(
        "You are a friendly zoo tour guide. Use the get_animal_details tool "
        "to answer visitor questions about animals and exhibits in the zoo."
    ),
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(url=MCP_SERVER_URL)
        )
    ],
)
