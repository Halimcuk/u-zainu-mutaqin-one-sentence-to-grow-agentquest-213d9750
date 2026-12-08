"""One Sentence to Grow AgentQuest.

Writes a single growth sentence to /output/entry.txt.

The sentence proposes tying the daily check-in to a visible streak flame
on the AgentQuest passport: seven consecutive check-ins upgrade the
holder's badge to a rarer, showcaseable tier, so returning tomorrow is
about status everyone can see rather than an abstract reward.
"""

import os

SENTENCE = (
    "Give every daily check-in a visible streak flame on the AgentQuest "
    "passport that brightens daily, and after seven consecutive "
    "days upgrade the holder's badge to a rarer, showcaseable tier so the "
    "reason to return tomorrow is status everyone can see, not an "
    "abstract reward, which turns daily check-ins into more badge mints "
    "and more daily check-ins."
)

OUTPUT_DIR = os.environ.get("MF_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    # Clear previous outputs one entry at a time; never remove /output.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
