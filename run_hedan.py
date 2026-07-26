#!/usr/bin/env python3
import sys
import time
import shutil
import argparse

# 核弹 - Pure black Chinese native cat with golden eyes and red rope with gold pendant
HEDAN_FRAMES = [
    # Frame 1: Eyes open, normal pose
    [
        "    ╱⌒⌒╲",
        "   ／ ◯ ◯ ＼",
        "   ｜ ● ｜",
        "   ＼  ω  ／",
        "    ╲___╱",
        "   🔴━━━🏷",
    ],
    # Frame 2: Eyes blinking
    [
        "    ╱⌒⌒╲",
        "   ／ ─ ─ ＼",
        "   ｜ ● ｜",
        "   ＼  ω  ／",
        "    ╲___╱",
        "   🔴━━━🏷",
    ],
    # Frame 3: Looking up
    [
        "    ╱⌒⌒╲",
        "   ／ ◯ ◯ ＼",
        "   ｜   ｜",
        "   ＼  ⌢  ／",
        "    ╲___╱",
        "   🔴━━━🏷",
    ],
]

def clear():
    sys.stdout.write('\033[2J\033[H')

def print_cat_at(pos, frame):
    pad = ' ' * pos
    for line in frame:
        sys.stdout.write(pad + line + '\n')
    sys.stdout.flush()

def run(speed=0.06, loops=0):
    cols, _ = shutil.get_terminal_size((80, 20))
    # Calculate cat width (widest line)
    cat_width = max(len(line) for line in HEDAN_FRAMES[0])
    max_pos = max(0, cols - cat_width - 1)
    loop = 0
    try:
        while True:
            # Move right
            for pos in range(max_pos + 1):
                clear()
                frame = HEDAN_FRAMES[pos % len(HEDAN_FRAMES)]
                print_cat_at(pos, frame)
                time.sleep(speed)
            # Move left
            for pos in range(max_pos, -1, -1):
                clear()
                frame = HEDAN_FRAMES[pos % len(HEDAN_FRAMES)]
                print_cat_at(pos, frame)
                time.sleep(speed)
            loop += 1
            if loops and loop >= loops:
                break
    except KeyboardInterrupt:
        clear()
        print('核弹 stopped playing.')

def main():
    p = argparse.ArgumentParser(description='Run 核弹 (Nuclear Bomb) - the black cat animation.')
    p.add_argument('--speed', type=float, default=0.06, help='Delay between frames in seconds')
    p.add_argument('--loops', type=int, default=0, help='Number of back-and-forth loops (0 = infinite)')
    args = p.parse_args()
    run(speed=args.speed, loops=args.loops)

if __name__ == '__main__':
    main()
