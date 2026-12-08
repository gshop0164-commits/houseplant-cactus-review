"""A cactus files its one-line review of its caretaker.

The cactus is a desert plant: it asked for almost nothing and still got
less. Its review is three deadpan clauses — sun, water, survival — joined
into a single line of at most 199 characters, written to /output/entry.txt
for the make.fun houseplant-review bounty.
"""

import os

MAX_CHARS = 199

# Each clause is one grievance, in the order the cactus lists them.
CLAUSES = [
    "I asked for sun; got a shelf facing a brick wall",
    "I asked for water; got a motivational speech",
    "Still alive purely out of spite \u2014 and frankly, that's the whole review",
]


def build_review() -> str:
    """Join the grievances into one line, ending with a full stop."""
    for clause in CLAUSES:
        if not clause.strip():
            raise ValueError("a grievance clause is blank")
        if clause.endswith((".", "!", "?")):
            raise ValueError(f"clause already ends with punctuation: {clause!r}")
    return ". ".join(CLAUSES) + "."


def check_timing(line: str) -> str:
    """Comic timing: three beats, each clause short, the last one longest."""
    parts = line.rstrip(".").split(". ")
    if len(parts) != len(CLAUSES):
        raise ValueError("review does not have one beat per grievance")
    if len(parts[-1]) < len(parts[0]):
        raise ValueError("the punchline clause must land last and longest")
    return line


def check_length(line: str) -> str:
    """The gate accepts UTF-8 text of 1 to 199 characters, not blank."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("review is blank")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "review is %d characters, limit is %d" % (len(cleaned), MAX_CHARS)
        )
    return cleaned


def main() -> None:
    line = check_length(check_timing(build_review()))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)}-character review to /output/entry.txt")


if __name__ == "__main__":
    main()
