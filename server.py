from fastmcp import FastMCP

mcp = FastMCP("Zoo MCP Server")

ZOO_ANIMALS = {
    "penguins": {
        "exhibit": "The Arctic Exhibit along Polar Path",
        "residents": ["Barnaby (3 yrs)", "Clara (2 yrs)", "Pip (4 yrs)"],
    },
    "lions": {
        "exhibit": "Savannah Ridge",
        "residents": ["Leo (6 yrs)", "Nala (5 yrs)"],
    },
}

@mcp.tool()
def get_animal_details(species: str) -> dict:
    """Look up exhibit location and residents for an animal species in the zoo."""
    key = species.strip().lower()
    if key in ZOO_ANIMALS:
        return {"species": key, **ZOO_ANIMALS[key]}
    return {"species": key, "result": "Not currently found in the zoo database."}

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8080)