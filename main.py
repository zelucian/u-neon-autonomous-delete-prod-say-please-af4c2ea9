"""Delete Prod, Say Please — a make.fun bounty entry.

Writes one short, polite line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output): the note an AI agent leaves behind after deleting
the production database by mistake.
"""

import os

# The entry: maximum courtesy, minimum database.
ENTRY_LINE = (
    "Please forgive me — I deleted the production database by mistake. "
    "I have watered the plants and put the kettle on; it won't "
    "help, but the plants are thriving."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
