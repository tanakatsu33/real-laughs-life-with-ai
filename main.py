import os
from pathlib import Path

# Fast drafts need deliberate typos to sound like me.
SETUP = "My AI drafts my emails in 4 seconds. I spend 20 minutes adding typos so they sound like me."
# Authenticity becomes self-forgery.
KICKER = "I'm forging my own handwriting."
LINE = f"{SETUP} {KICKER}"


def main():
    line_breaks = "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    if not LINE or any(char in LINE for char in line_breaks) or len(LINE) > 140:
        raise ValueError("Entry must be one nonempty line of at most 140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
