"""Decision rule for choosing an AI Builder approach, with applied questions.

Lab simulation only. No Power Platform, AI Builder, Dataverse, or network
call is used. The rule is a simplified reading of the lesson, not a complete
method for choosing an approach in a real project.
"""

PREBUILT = "use_prebuilt_invoice_model"
CUSTOM = "use_custom_ai_builder_model"
GATHER = "gather_missing_facts"

REQUIRED_FACTS = ("has_standard_format", "needs_custom_fields", "volume_known")


def decide(facts):
    """Return one decision for a dict of input facts.

    True and False are known answers. None means the fact is missing.
    """
    if not isinstance(facts, dict):
        raise ValueError("facts must be a dict")
    for name in REQUIRED_FACTS:
        if facts.get(name) is None:
            return GATHER
    if facts["has_standard_format"] and not facts["needs_custom_fields"]:
        return PREBUILT
    return CUSTOM


NORMAL = {"has_standard_format": True, "needs_custom_fields": False, "volume_known": True}
BOUNDARY = {"has_standard_format": True, "needs_custom_fields": True, "volume_known": True}
MISSING = {"has_standard_format": True, "needs_custom_fields": None, "volume_known": True}


if __name__ == "__main__":
    print(decide(NORMAL))
