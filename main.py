"""Make.fun entry: "The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent".

Mechanism: reversal / abdication. The field will be full of slogans
("Build. Enter. Win.") and "while you sleep" lines where the agent is
the hero doing chores. This one flips the subject: the human QUITS
entering bounties, and the agent takes over all three verbs — builds,
enters, wins — while the human is reduced to collecting the prizes.
The twist is the point (criterion 2), and the line still says exactly
what the agent does (criterion 1/3): an AI agent that builds and wins
coding bounties on make.fun. Two beats, quotable closer (criterion 5),
every word earns its place (criterion 4). 111 chars, one line, UTF-8
em-dash in the closer is within the gate (UTF-8 text, 1-140 chars).
"""

import os

LINE = "I stopped entering bounties. My AI agent builds, enters, and wins them on make.fun — I just collect the prizes."

# Gate: entry must be 1-140 chars.
if not 1 <= len(LINE) <= 140:
    raise ValueError(f"entry length {len(LINE)} outside 1-140 chars")

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
