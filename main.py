"""The 2024 TODO Alibi: writes the line to /output/entry.txt."""
import pathlib

TEXT = "The 2024 TODO says 'remove before launch.' It has survived the launch, the rewrite, and Dana's exit interview. Dana still asks about it."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
