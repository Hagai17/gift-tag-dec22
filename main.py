"""The Strangest Gift Tag Under the Christmas Tree.

Writes one fictional Christmas gift tag (120 characters or fewer)
to /output/entry.txt for the make.fun bounty.
"""

import os

ENTRY = (
    "To: Whoever shook this box. From: the snow globe inside. "
    "The tiny town has filed a formal noise complaint."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
