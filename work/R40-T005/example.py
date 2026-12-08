"""Validate a local server-launch configuration, with a redacted summary.

Lab simulation only. The launcher is a callable interface. The local
adapter below records calls and never starts a process. It is NOT a
real service, and it does not show what a real launch would do.
"""

REDACTED = "<redacted>"


class ConfigError(ValueError):
    """Raised when a launch configuration breaks one of the rules."""


def validate(config):
    """Check the rules and return a redacted summary.

    Rules:
    - 'command' must be present and a non-empty string.
    - 'args' must be a list of strings, not a single string.
    - 'env' is a dict of names to values; only names are shown.
    """
    if not isinstance(config, dict):
        raise ConfigError("config must be a dict")
    command = config.get("command")
    if not isinstance(command, str) or not command.strip():
        raise ConfigError("command is required")
    args = config.get("args", [])
    if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
        raise ConfigError("args must be a list of strings, not a single string")
    env = config.get("env", {})
    if not isinstance(env, dict):
        raise ConfigError("env must be a dict")
    return {
        "command": command,
        "args": list(args),
        "env": {name: REDACTED for name in env},
    }


class LocalAdapter:
    """Deterministic stand-in for a real launcher. Records calls only."""

    def __init__(self):
        self.launch_calls = []

    def launch(self, summary):
        self.launch_calls.append(summary)
        return "recorded, not launched"


def validate_and_launch(config, launcher):
    """Validate first; launch only if validation passes."""
    summary = validate(config)
    return launcher.launch(summary)


if __name__ == "__main__":
    adapter = LocalAdapter()
    result = validate_and_launch(
        {"command": "python", "args": ["server.py"], "env": {"API_KEY": "secret-value"}},
        adapter,
    )
    print(result)
    print(adapter.launch_calls[0])
