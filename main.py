"""One Instant Noodle Pack, One Genius Upgrade - make.fun entry.

Writes the one-sentence noodle upgrade to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic, stdlib only,
no network, no clock, no file reads outside this repository.

The single upgrade is the jammy soft-boiled egg: the one move every
ramen shop uses, doable at home in six and a half minutes, whose
golden yolk turns plain broth silky and restaurant-grade.
"""

import os

ENTRY = (
    "Crack a jammy soft-boiled egg over the steaming noodles and watch "
    "its golden yolk spill into the broth, turning every slurp silky, "
    "rich, and restaurant-worthy."
)


def main():
    line = ENTRY
    if not line or line != line.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if not 1 <= len(line) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise SystemExit("written entry.txt does not match the gated line")


if __name__ == "__main__":
    main()
