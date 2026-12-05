"""The Last Ferry: a four-line game pitch for The Hundred-Play Pitch Jam.

The program writes exactly four lines to entry.txt:
  1. Name
  2. Hook (one sentence on why it is fun)
  3. Core loop (what the player does in the first 30 seconds)
  4. Why replay (what changes between runs and pulls the player back)

Standard library only, so it runs in the grader's Python 3.13 sandbox.
"""

import os

PITCH_LINES = [
    "The Last Ferry",
    "You pilot the only ferry across a river that redraws its banks "
    "every night, and your passengers pay in memories, not coins.",
    "In the first thirty seconds you throttle up, read the current, "
    "and steer around a sandbar to reach the first lantern dock "
    "before the fog closes in.",
    "Every run reshuffles the river's twelve bends, forty passengers "
    "and their stories, and the fog's one hidden shortcut, and each "
    "memory you collect unlocks a new dock on the far bank, so chasing "
    "all forty memories is the reason to sail again.",
]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = "\n".join(PITCH_LINES) + "\n"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
