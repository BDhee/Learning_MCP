from mcp.server import MCPServer


# mcp server object
mcp = MCPServer("hello-mcp")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: Sum of two numbers.
    """
    return a + b

@mcp.tool()
def sub(a: int, b: int) -> int:
    """Subtract the second number from the first number.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: Difference between two numbers.
    """
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers.

    Args:
        a (int): Number 1.
        b (int): Number 2.

    Returns:
        int: Product of two numbers.
    """
    return a * b

@mcp.tool()
def divide(a: int, b: int) -> float:
    """Divide the first number by the second number.

    Args:
        a (int): Dividend.
        b (int): Divisor.

    Returns:
        float: Quotient of the division.

    Raises:
        ZeroDivisionError: If the divisor is zero.
    """
    return a / b

@mcp.tool()
def modulus(a: int, b: int) -> int:
    """Calculate the remainder after division.

    Args:
        a (int): Dividend.
        b (int): Divisor.

    Returns:
        int: Remainder after division.

    Raises:
        ZeroDivisionError: If the divisor is zero.
    """
    return a % b


@mcp.resource("calc://constants")
def constants() -> str:
    return (
        "pi = 3.14\n"
        "1 inch = 2.54 cm\n"
        "1 foot = 12 inches\n"
        "e = 2.71\n"
    )

@mcp.resource("calc://table/{number}")
def table(number: int) -> str:
    """Generate a multiplication table for a given number.

    Args:
        number (int): The number for which to generate the table.

    Returns:
        str: Multiplication table for the given number.
    """
    return "\n". join(f"{number} * {i} = {number * i}" for i in range (1, 11))

if __name__ == "__main__":
    mcp.run(transport="stdio")