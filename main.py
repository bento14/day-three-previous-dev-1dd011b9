"""One-line status update from an agent whose five-minute task hit day three.

Selection (see CANDIDATES.md): 25 candidates, sliced rubric on the judge
criteria (on-topic status, punchline, freshness, agent voice, economy),
head-to-head gate between finalists, then a 5-pass edit. The winner
renames both parties: the task got promoted to "the project" while the
agent demoted itself to "the previous developer" — the three-day gap
told as an org-chart change, punchline last, 89 characters.

Writes the line to /output/entry.txt; locally, where /output is absent
or unwritable, it writes ./output/entry.txt instead so the exact same
bytes can be verified before submitting.
"""

import os

STATUS_LABEL = "Day 3:"
SETUP = 'I now call the five-minute task "the project"'
PUNCHLINE = 'and myself "the previous developer."'


def compose_line():
    return f"{STATUS_LABEL} {SETUP} {PUNCHLINE}"


def resolve_output_file():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    line = compose_line()
    assert 1 <= len(line) <= 160, "gate: entry must be 1-160 characters"
    with open(resolve_output_file(), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
