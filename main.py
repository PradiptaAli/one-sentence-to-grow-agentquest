"""Write one sentence to /output/entry.txt proposing streak-badge progress
and one-tap minting on the check-in screen. The entry must be 1–240 characters.
"""

from pathlib import Path

ENTRY = (
    "On the check-in screen, show how many daily check-ins remain until the next "
    "free streak badge so players know how close they are, then let them mint "
    "it on that screen as soon as it unlocks."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 240 or not ENTRY.strip():
        raise SystemExit("Error: entry must contain 1–240 characters and cannot be blank.")

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
