"""Mock tools for react-agent-fundamentals."""
from __future__ import annotations


def calc(expr: str) -> str:
    """Eval a simple math expression."""
    return str(eval(expr, {'__builtins__': {}}, {}))


def weather(city: str) -> str:
    """Return a fake weather string for a city."""
    return f'72F sunny in {city}'


def search(query: str) -> str:
    """Return a fake search snippet."""
    return f'top hit for {query}: lorem ipsum'


TOOLS = {
"calc": calc,
"weather": weather,
"search": search,
}
