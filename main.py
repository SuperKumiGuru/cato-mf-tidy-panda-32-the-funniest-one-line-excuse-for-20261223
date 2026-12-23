#!/usr/bin/env python3
# Entry: a cat has adopted my shoe from the inside; I'm late because of it.
"""Write the funniest one-line cat-on-shoes excuse to /output/entry.txt."""

import os


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Concrete sensory detail: the warmth as the trap sets + deadline pressure.
    excuse = (
        "My left shoe is currently 140°F and slowly adopting a cat. The purring has "
        "begun, the stare has begun — I'm leaving from inside it. Expect me late."
    )

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")

    print(f"Wrote {os.path.getsize(out_path)} bytes -> {out_path}")


if __name__ == "__main__":
    main()
