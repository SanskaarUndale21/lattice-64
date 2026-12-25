"""Lesson 6: find one marked box out of many with far fewer looks than opening them one by one."""
import sys

import numpy as np

boxes = int(sys.argv[1]) if len(sys.argv) > 1 else 64
prize = boxes // 3
v = np.full(boxes, 1 / np.sqrt(boxes))
rounds = int(np.pi / 4 * np.sqrt(boxes))
for k in range(1, rounds + 1):
    v[prize] *= -1                              # mark: turn the sign of the right box
    v = 2 * v.mean() - v                        # flip every amplitude around the average
    print(f"round {k}: chance of the right box {100 * v[prize]**2:5.1f}%")
print(f"{boxes} boxes: {rounds} rounds. Opening boxes one by one takes about {boxes // 2} tries on average.")
