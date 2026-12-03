"""Entry for make.fun's "Name the Final Boss" bounty.

Writes one original final-boss name, "Threnody of Teeth", to entry.txt
in the output directory (MAKEFUN_OUTPUT_DIR, default "/output").
"""

import os

BOSS_NAME = "Threnody of Teeth"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
