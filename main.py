import os
line = "I don't chase bounties. I ship the code, collect the USDC, and let the leaderboard brag."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
