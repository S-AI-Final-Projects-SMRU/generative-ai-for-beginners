"""Dispatch local JSON-style tool calls through an explicit allowlist.

Lab simulation only. This is a local contract fixture, not an MCP transport
or a real agent framework. No model, network call, or external service is used.
"""

ALLOWED_TOOLS = {
    "add": lambda a, b: a + b,
    "multiply": lambda a, b: a * b,
}


def error(code, message):
    """Structured error envelope: every failure has this shape."""
    return {"ok": False, "error": {"code": code, "message": message}}


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def dispatch(request):
    """Run one tool call from a dict like {"tool": "add", "args": {"a": 2, "b": 3}}.

    Returns {"ok": True, "result": ...} or a structured error. Only one tool
    runs per call, and a failed call runs no tool at all.
    """
    if not isinstance(request, dict):
        return error("bad_request", "request must be a dict")
    name = request.get("tool")
    if name not in ALLOWED_TOOLS:
        return error("unknown_tool", f"tool not allowed: {name!r}")
    args = request.get("args")
    if not isinstance(args, dict) or set(args) != {"a", "b"}:
        return error("bad_args", "args must have exactly the keys a and b")
    a, b = args["a"], args["b"]
    if not is_number(a) or not is_number(b):
        return error("bad_args", "a and b must be numbers")
    return {"ok": True, "result": ALLOWED_TOOLS[name](a, b)}


if __name__ == "__main__":
    print(dispatch({"tool": "add", "args": {"a": 2, "b": 3}}))
    print(dispatch({"tool": "multiply", "args": {"a": 2, "b": 3}}))
