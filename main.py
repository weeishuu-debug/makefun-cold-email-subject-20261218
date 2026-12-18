"""Write the cold-email subject-line formula to /output/entry.txt."""

import os

ENTRY = (
    "Formula: {{firstName}}, {{trigger}} → {{outcome}}? "
    "Example: Maya, hiring 20 reps → onboarding in half the time?"
)


def main() -> None:
    assert len(ENTRY) <= 280 and len(ENTRY.split()) < 40
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
