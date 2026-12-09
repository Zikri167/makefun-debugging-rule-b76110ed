"""Write the one-sentence debugging rule to the entry file."""

from pathlib import Path

ENTRY = (
    "When a job reports success but its owed row, file, or message is "
    "missing, remove every catch-all handler on that path for one run so "
    "the swallowed error crashes loudly with its original stack."
)

CANDIDATE_PATHS = (
    Path("/output/entry.txt"),
    Path("output/entry.txt"),
    Path("/tmp/entry.txt"),
)


def main() -> None:
    for path in CANDIDATE_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate path")


if __name__ == "__main__":
    main()
