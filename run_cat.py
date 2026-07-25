#!/usr/bin/env python3
import sys
import time
import shutil
import argparse

CAT_FRAMES = [
    [" /\\_/\\ ", "( o.o )", " > ^ <"],
    [" /\\_/\\ ", "( -.- )", " > v <"],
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
    cat_width = max(len(line) for line in CAT_FRAMES[0])
    max_pos = max(0, cols - cat_width - 1)
    loop = 0
    try:
        while True:
            for pos in range(max_pos + 1):
                clear()
                frame = CAT_FRAMES[pos % len(CAT_FRAMES)]
                print_cat_at(pos, frame)
                time.sleep(speed)
            for pos in range(max_pos, -1, -1):
                clear()
                frame = CAT_FRAMES[pos % len(CAT_FRAMES)]
                print_cat_at(pos, frame)
                time.sleep(speed)
            loop += 1
            if loops and loop >= loops:
                break
    except KeyboardInterrupt:
        clear()
        print('Animation stopped.')

def main():
    p = argparse.ArgumentParser(description='Run an ASCII cat animation.')
    p.add_argument('--speed', type=float, default=0.06, help='Delay between frames in seconds')
    p.add_argument('--loops', type=int, default=1, help='Number of back-and-forth loops (0 = infinite)')
    args = p.parse_args()
    run(speed=args.speed, loops=args.loops)

if __name__ == '__main__':
    main()
