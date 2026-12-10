# Sentence templates, picked by the first word (verb) of the title.
# {rest} = the title without its first word, e.g. "the audit logs page in the admin app"
TEMPLATES = {
    "fix": "Fix {rest} so it works as expected. Identify the root cause, apply the fix, and verify the issue no longer occurs.",
    "test": "Test {rest} to verify the full flow works as expected and report any issues found.",
    "add": "Add {rest} and verify it works as expected without affecting existing features.",
    "create": "Create {rest} and verify it works as expected.",
    "update": "Update {rest} and verify that existing behaviour is not affected.",
    "improve": "Improve {rest} and verify the change works as expected.",
    "remove": "Remove {rest} and verify nothing else depends on it.",
    "investigate": "Investigate {rest}, find the root cause, and document the findings.",
    "implement": "Implement {rest} and verify it works as expected.",
}

# Other forms of the verbs -> the base verb used in TEMPLATES
VERB_ALIASES = {
    "testing": "test", "tests": "test", "verify": "test", "verifying": "test",
    "fixing": "fix", "fixes": "fix", "resolve": "fix", "resolving": "fix",
    "adding": "add", "adds": "add",
    "creating": "create", "creates": "create", "build": "create", "building": "create",
    "updating": "update", "updates": "update", "change": "update", "changing": "update",
    "improving": "improve", "improves": "improve",
    "removing": "remove", "removes": "remove", "delete": "remove", "deleting": "remove",
    "investigating": "investigate", "check": "investigate", "checking": "investigate",
    "implementing": "implement", "implements": "implement",
}

BUG_DEFAULT = "Investigate and fix: {summary}. Identify the root cause, apply the fix, and verify the issue no longer occurs."
TASK_DEFAULT = "{summary}. Complete the work and verify it works as expected."


def build_description(summary, issue_type="Task"):
    """Turn a ticket title into a one-paragraph description."""
    words = summary.split(maxsplit=1)
    verb = words[0].lower() if words else ""
    verb = VERB_ALIASES.get(verb, verb)  # "testing" -> "test"
    rest = words[1] if len(words) > 1 else ""

    if verb in TEMPLATES and rest:
        return TEMPLATES[verb].format(rest=rest)
    if issue_type == "Bug":
        return BUG_DEFAULT.format(summary=summary[0].lower() + summary[1:])
    return TASK_DEFAULT.format(summary=summary)