from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")

# Tool: add two numbers
@mcp.tool
def add(a:float, b: float) -> float:
    """ Add two numbers togather
    Args:
        a: Fisrt Number
        b: Second Number

    Returns:
        The sum of a & b 
       """
    return a + b

# Tool: Generate a random number
@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """Generate a random number within a range.
    Args:
        min_val: Minimum Value (default: 1)
        max_val: Maximun Value (default: 100)

    Returns:
        A random integer between min_val and max_val
    """
    return random.randint(min_val, max_val)

# Resource: Server information
@mcp.resource('info://server')
def server_info() -> str:
    """ Get information about this server. """
    info = {
        "name": 'Simple Calculator Server',
        'version': '1.0.0',
        'description': 'A basic MCP server with math tools',
        'tools': ['add', 'random_number'],
        'author': 'Dhvanit Yadav'
    }
    return json.dumps(info, indent= 2)

# start the server
if __name__ == '__main__':
    mcp.run(transport="http", host= '0.0.0.0', port= 8000)