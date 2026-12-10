"""Render a prompt template from declared variables, with validation.

Lab simulation only. No model, network call, or API is used. Rendering a
template does not, by itself, prevent prompt injection: a model may still
follow instructions written inside user data.
"""

import re

PLACEHOLDER = re.compile(r"\{\{(\w+)\}\}")

# Fixed instruction text, written by the developer. Never edited by users.
TEMPLATE = "Write a short greeting for {{name}} about {{topic}}."
DECLARED = ("name", "topic")


class TemplateError(ValueError):
    """Raised when values do not match the declared variables."""


def render(template, values, declared=DECLARED):
    """Fill {{name}} placeholders from values.

    Rules:
    - every declared variable must have a value (a missing topic fails)
    - every supplied key must be declared (an unknown key fails)
    - values are inserted as literal text; braces inside a value are left alone
    """
    if not isinstance(values, dict):
        raise TemplateError("values must be a dict")
    missing = [name for name in declared if name not in values]
    if missing:
        raise TemplateError(f"missing values: {', '.join(missing)}")
    unknown = [key for key in values if key not in declared]
    if unknown:
        raise TemplateError(f"unknown keys: {', '.join(unknown)}")
    # One pass over the template only: values are never re-scanned for placeholders.
    return PLACEHOLDER.sub(lambda match: str(values[match.group(1)]), template)


if __name__ == "__main__":
    print(render(TEMPLATE, {"name": "Asha", "topic": "photosynthesis"}))
