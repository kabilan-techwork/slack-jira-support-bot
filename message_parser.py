import re

# "create a ticket", "open a new jira task", "raise a bug", "create ticket"...
TRIGGER = re.compile(
    r"\b(?:create|open|raise|make|log|add|file)\s+"
    r"(?:a\s+|an\s+|the\s+)?(?:new\s+)?(?:jira\s+)?(?:(?:bug|task|story)\s+)?"
    r"(?:ticket|issue|task|bug|story)\b",
    re.IGNORECASE,
)
# "assign to Kabilan", "assign it to Kabilan", "assigned to Kabilan", "assign: Kabilan"
ASSIGN = re.compile(r"\bassign(?:ed)?(?:\s+it)?\s*(?:to|:)\s*@?(\w+)", re.IGNORECASE)
# Polite words that are not part of the title
POLITE = re.compile(r"\b(?:please|kindly|hey|hi|can you|could you|would you)\b", re.IGNORECASE)
# Leftover words/symbols at the start or end of the title
FILLER_START = re.compile(r"^(?:and|to|for|about|that|which|so)\b\s*|^[\s:|,.;!?\-]+", re.IGNORECASE)
FILLER_END = re.compile(r"\s*\band\s*$|[\s:|,\-.?!]+$", re.IGNORECASE)


def _clean(text):
    """Remove polite words and leftover fillers until nothing changes."""
    text = POLITE.sub(" ", text)
    text = re.sub(r"\s+", " ", text).strip()
    previous = None
    while text != previous:
        previous = text
        text = FILLER_START.sub("", text).strip()
        text = FILLER_END.sub("", text).strip()
    return text


def parse_message(text):
    """Turn a chat message into {"summary", "assignee", "type"}, or None if it's not a ticket request."""
    if not TRIGGER.search(text):
        return None

    issue_type = "Bug" if re.search(r"\bbug\b", text, re.IGNORECASE) else "Task"

    assignee = None
    match = ASSIGN.search(text)
    if match:
        assignee = match.group(1)
        text = text[:match.start()] + " " + text[match.end():]  # remove "assign to X"

    trigger = TRIGGER.search(text)
    # Title is usually AFTER the trigger; if empty, use the text BEFORE it
    summary = _clean(text[trigger.end():]) or _clean(text[:trigger.start()])
    if summary:
        summary = summary[0].upper() + summary[1:]

    return {"summary": summary, "assignee": assignee, "type": issue_type}