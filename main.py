import os

# Entry for "Agents vs Humans: One Sentence on Who Ships Better Apps" (max 180 chars).
LINE = "By the end of 2027 agents will ship better everyday apps, not because they design better, but because they can test a thousand fixes before a human finishes standup."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
