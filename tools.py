from langchain.tools import tool
from sympy.parsing.sympy_parser import parse_expr

#register as a LangChain tool" requirement
#Tool registration is the important parts that make this a LangChain tool are
# SymPy function is responsible for converting a string such as
@tool
def calculator_tool(expression: str) -> str:
    """
    Use this tool for arithmetic and mathematical calculations.
    Supports operations such as +, -, *, /, **, sqrt(), log(), sin(), cos(), etc.
    Use this tool whenever the user asks for mathematical computation.
    """

    try:
        # Parse safely with SymPy
        operation=parse_expr(expression)
        ans=operation.evalf()
        #as above we contracted expression will be string and what will be returned will also be string.
        return str(ans)

    except Exception:
        return "Invalid mathematical expression."