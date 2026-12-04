NOTES = {
    "agent": (
        "An agent is a model plus tools plus a loop. The model decides "
        "the next step. Your code runs tools and feeds results back."
    ),
    "tool call": (
        "A tool call is the model's request to run a function. It includes "
        "a name, a JSON argument object, and a call id you must echo back."
    ),
    "instructions": (
        "Instructions are the standing rules for the agent. They stay "
        "separate from the user's messages and apply on every turn."
    ),
}


def lookup_note(topic: str) -> str:
    """Return a study note, or the list of topics when nothing matches."""
    key = topic.strip().lower()
    if key in NOTES:
        return NOTES[key]
    known = ", ".join(NOTES)
    return f"No note for {topic!r}. Known topics: {known}."


if __name__ == "__main__":
    print(lookup_note("agent"))
    print(lookup_note("tool call"))
    print(lookup_note("instructions"))
    print(lookup_note("unknown topic"))