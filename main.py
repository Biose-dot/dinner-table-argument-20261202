"""Dinner-table argument line — make.fun entry.

Why this line won the internal tournament: the ketchup-on-steak debate is
universal (every family has fought it), the "$40 ribeye" is a concrete,
checkable detail rather than a vague insult, and the twist flips the blame
at the end — the steak was already dead, dry, and begging for help before
the bottle ever came out, so the ketchup is the rescue, not the crime.

Output contract: the grader runs this program on a read-only filesystem
with CWD "/", so the entry MUST be written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) — never to a relative path.
"""

import os

ENTRY = "Ketchup on steak is not a crime — your $40 ribeye was already dead, dry, and begging for help before I ever touched the bottle."


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
