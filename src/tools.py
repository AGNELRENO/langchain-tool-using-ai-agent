
import ast
import operator

from langchain.tools import tool
from ddgs import DDGS


# ==========================================
# TOOL 1: SAFE CALCULATOR
# ==========================================

ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
}


def evaluate_expression(node):

    if isinstance(node, ast.Expression):
        return evaluate_expression(node.body)

    if isinstance(node, ast.Constant):
        if type(node.value) in (int, float):
            return node.value

    if isinstance(node, ast.UnaryOp):
        value = evaluate_expression(node.operand)

        if isinstance(node.op, ast.UAdd):
            return value

        if isinstance(node.op, ast.USub):
            return -value

    if isinstance(node, ast.BinOp):

        operation = ALLOWED_OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported mathematical operator")

        left = evaluate_expression(node.left)
        right = evaluate_expression(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent is too large")

        result = operation(left, right)

        if abs(result) > 1e100:
            raise ValueError("Calculation result is too large")

        return result

    raise ValueError("Invalid mathematical expression")


@tool
def calculator(expression: str) -> str:
    """
    Perform accurate mathematical calculations.

    Use this tool for addition, subtraction, multiplication,
    division, percentages, powers and large calculations.
    """

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate_expression(tree)

        return f"Calculation result: {result}"

    except Exception as error:
        return f"Calculator error: {error}"


# ==========================================
# TOOL 2: WEB SEARCH
# ==========================================

@tool
def web_search(query: str) -> str:
    """
    Search the internet for current information,
    recent news, statistics and externally verifiable facts.
    Use this tool when up-to-date information is required.
    """

    try:
        with DDGS() as search:

            results = list(
                search.text(
                    query,
                    max_results=5
                )
            )

        if not results:
            return "No search results found."

        output = []

        for index, result in enumerate(results, start=1):

            output.append(
                f"""
Result {index}
Title: {result.get('title', 'N/A')}
URL: {result.get('href', 'N/A')}
Information: {result.get('body', 'N/A')}
"""
            )

        return "\n".join(output)

    except Exception as error:
        return f"Web search error: {error}"


# ==========================================
# REGISTER AVAILABLE TOOLS
# ==========================================

TOOLS = [
    calculator,
    web_search
]
