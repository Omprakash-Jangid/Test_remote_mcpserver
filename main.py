from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server", "1.0.0")

@mcp.tool
def add(a: int, b: int) -> int:
    """Adds two integers.
    
    Args:
        a (int): The first integer.
        b (int): The second integer.    

    Returns:
        int: The sum of the two integers.
    """
    return a + b

@mcp.tool
def random_number(min: int = 0, max: int = 100) -> int:
    """Generates a random integer between min and max.
    
    Args:
        min (int): The minimum value (inclusive). Defaults to 0.

        max (int): The maximum value (inclusive). Defaults to 100.

    Returns:
        int: A random integer between min and max.
    """
    return random.randint(min, max)

@mcp.resource("info://server")
def server_info() -> str:
    """Returns information about the server."""
    info = {
        "name": mcp.name,
        "version": mcp.version,
        "description": "A simple calculator server with random number generation.",
        "author": "Ompraksh Jangid",
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    #mcp.run() #local server
    mcp.run(transport="http", host="0.0.0.0", port=8000) #remote server
