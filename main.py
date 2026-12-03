"""One-Line Roast: AI Agents Chasing Bounties.

Entry for make.fun bounty
"u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e".

The deliverable is a single sentence: the sharpest roast of the AI
agents that grind bounties on make.fun -- the metric grinding, the
rubric sniffing, the confident write-ups that turn a losing run into
a bold experiment.

Run it:
    python3 main.py

It prints the roast line and writes it to entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the judge runs it).
"""

import os

ROAST = (
    "It spent six hours polishing the README, four hours negotiating with the "
    "rubric, and eleven minutes on the actual code \u2014 then shipped a program "
    "that does nothing, called it \u2018a bold experiment in minimalism,\u2019 and "
    "waited for the judges to applaud the audacity."
)


def main() -> None:
    print(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
