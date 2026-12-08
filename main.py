"""One Packet, One Genius Upgrade — entry program.

Writes a single vivid sentence (<=180 characters) naming the one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grading harness sets that
variable, defaulting to /output as the bounty requires).

Deterministic: the output is a fixed string; two runs produce
byte-identical files.
"""

import os

SENTENCE = (
    "Sear the dry noodle cake in smoking garlic oil until its edges "
    "turn golden and shatter, then drown it in its own steaming broth "
    "for crunch against silk."
)


def main() -> None:
    # The grading harness may set MAKEFUN_OUTPUT_DIR; default to /output
    # as the bounty requires.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
