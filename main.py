from fastmcp import FastMCP

mcp = FastMCP("arithmetic-mcp-erver")

def _as_number(x):
    # Accept int/floats or numeric strings: raise clean error otherwise
    if isinstance(x, (int,float)):
        return float(x)
    if isinstance(x, str):
        return float(x.strip())
    raise TypeError("Expected a number int/float or numeric string")


@mcp.tool
def add(a:float, b:float) -> float:
    """ Add two numbers """
    return _as_number(a) + _as_number(b)


@mcp.tool
def subract(a:float, b:float) -> float:
    """ Subract two numbers """
    return _as_number(a) - _as_number(b)


@mcp.tool
def multiply(a:float, b:float) -> float:
    """ Multiply two numbers """
    return _as_number(a) * _as_number(b)


@mcp.tool
def divide(a:float, b:float) -> float:
    """ Divide two numbers """
    return _as_number(a) / _as_number(b)


@mcp.tool
def modulus(a:float, b:float) -> float:
    """ Returns remainderof a division two numbers """
    return _as_number(a) % _as_number(b)


if __name__ == "__main__":
    mcp.run()