"""Command-line interface."""

import argparse
import sys

from . import core


def build_parser():
    parser = argparse.ArgumentParser(prog="habit", description="Track daily habits.")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="start tracking a new habit")
    add.add_argument("name")

    check = sub.add_parser("check", help="check in for today")
    check.add_argument("name")

    sub.add_parser("list", help="show all habits and streaks")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = core.load()

    try:
        if args.command == "add":
            core.add_habit(data, args.name)
            core.save(data)
            print(f"Added '{args.name}'.")
        elif args.command == "check":
            core.check_in(data, args.name)
            core.save(data)
            print(f"Checked in. Streak: {core.streak(data, args.name)} day(s).")
        elif args.command == "list":
            if not data:
                print("No habits yet. Try: habit add \"Read 20 pages\"")
            for name in data:
                print(f"{name}: {core.streak(data, name)} day streak")
    except (KeyError, ValueError) as err:
        print(err.args[0], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
