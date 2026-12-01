import curses
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).parent

HELP_LINES = [
    "Advent of Code - Help",
    "",
    "Up / k     Select previous day",
    "Down / j   Select next day",
    "d          Toggle input.txt / example.txt",
    "Enter      Run selected day",
    "h / ?      Toggle this help",
    "q / Esc    Quit",
    "",
    "Expected files:",
    "  day<N>/solution.py  (defines solution(lines) or main(lines))",
    "  day<N>/input.txt    (or example.txt in debug mode)",
]


def get_days():
    days = []
    for path in ROOT.glob("day*/solution.py"):
        num = path.parent.name.removeprefix("day")
        if num.isdigit():
            days.append(int(num))
    return sorted(days)


def get_input(day, debug=False):
    filename = "example.txt" if debug else "input.txt"
    with open(ROOT / f"day{day}" / filename) as f:
        for line in f:
            yield line.rstrip("\n")


def menu(stdscr, days):
    curses.curs_set(0)
    idx = len(days) - 1
    debug = False
    show_help = False

    while True:
        stdscr.erase()
        if show_help:
            try:
                for i, line in enumerate(HELP_LINES):
                    stdscr.addstr(i, 0, line)
            except curses.error:
                pass
            key = stdscr.getch()
            if key == ord("q"):
                return None, False
            show_help = False
            continue

        mode = "example.txt" if debug else "input.txt"
        header = f"Advent of Code [{mode}] (↑/↓: select, d: debug, Enter: run, ?: help, q: quit)"
        try:
            stdscr.addstr(0, 0, header)
            for i, day in enumerate(days):
                prefix = "> " if i == idx else "  "
                stdscr.addstr(i + 2, 0, f"{prefix}Day {day}")
        except curses.error:
            pass

        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("k")):
            idx = (idx - 1) % len(days)
        elif key in (curses.KEY_DOWN, ord("j")):
            idx = (idx + 1) % len(days)
        elif key == ord("d"):
            debug = not debug
        elif key in (ord("h"), ord("?")):
            show_help = True
        elif key in (10, 13, curses.KEY_ENTER):
            return days[idx], debug
        elif key in (27, ord("q")):
            return None, False


def main():
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print("\n".join(HELP_LINES))
        return

    days = get_days()
    if not days:
        print("No solutions found (expected day<N>/solution.py).")
        return

    try:
        day, debug = curses.wrapper(menu, days)
    except KeyboardInterrupt:
        return

    if day is None:
        return

    if debug:
        print("Using example input.")

    module = importlib.import_module(f"day{day}.solution")
    func = getattr(module, "solution", getattr(module, "main", None))
    if func is None:
        print(f"No 'solution' or 'main' function in day{day}/solution.py")
        return

    func(get_input(day, debug))


if __name__ == "__main__":
    main()
