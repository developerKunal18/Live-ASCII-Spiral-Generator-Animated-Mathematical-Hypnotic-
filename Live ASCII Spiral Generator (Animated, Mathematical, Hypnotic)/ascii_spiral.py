import os
import math
import time
import random

WIDTH = 80
HEIGHT = 40

def clear():
    os.system("cls" if os.name == "nt" else "clear")

chars = [" ", ".", "·", "*", "o", "O", "@", "#"]

def spiral_value(x, y, t):
    # Convert to center-based coordinates
    cx = WIDTH // 2
    cy = HEIGHT // 2
    dx = x - cx
    dy = y - cy

    r = math.sqrt(dx*dx + dy*dy)
    angle = math.atan2(dy, dx)

    # Spiral function
    val = math.sin(r * 0.3 - t + angle * 2) + math.cos(r * 0.15 + t * 0.7)

    return val

def main():
    t = 0
    try:
        while True:
            clear()
            frame = []

            for y in range(HEIGHT):
                row = ""
                for x in range(WIDTH):
                    v = spiral_value(x, y, t)
                    # Normalize value → index in ASCII list
                    idx = int((v + 2) / 4 * (len(chars) - 1))
                    idx = max(0, min(len(chars)-1, idx))
                    row += chars[idx]
                frame.append(row)

            print("\n".join(frame))
            t += 0.15
            time.sleep(0.05)
    except KeyboardInterrupt:
        clear()
        print("Exited Spiral Generator.")

if __name__ == "__main__":
    main()
