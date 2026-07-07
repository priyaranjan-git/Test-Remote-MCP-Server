from fastmcp import FastMCP
import random
import json



mcp = FastMCP("Calculator", "A simple calculator plugin for FastMCP.")

@mcp.tool(name="add", description="Add two numbers.")
async def add(a: float, b: float) -> float:
    return a + b


@mcp.tool(name="Random_Number", description="Generate a random number between 0 and 100.")
async def random_number(min_val: int =1, max_val: int =100) -> int:
    """Generate a random number between min_val and max_val.
    Args:
        min_val (int): The minimum value (inclusive).
        max_val (int): The maximum value (inclusive).   
    Returns:
        int: A random integer between min_val and max_val.
    """        
    return random.randint(min_val, max_val)


@mcp.resource("info://server")
async def server_info() -> str:
    """Get server information.
    Returns:
        str: A string containing server information.
    """
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A simple calculator plugin for FastMCP.",
        "tools": ["add", "Random_Number"],
        "authors": ["Priyaranjan Pandey"],
    }
    return json.dumps(info, indent=4)



if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)

