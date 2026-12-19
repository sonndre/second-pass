import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("state", type=Path)
    parser.add_argument("action", choices=["store", "pickup", "list"])
    parser.add_argument("code", nargs="?")
    args = parser.parse_args()
    if args.action != "list" and not args.code:
        parser.error("provide a locker code")

    occupied = json.loads(args.state.read_text()) if args.state.exists() else []
    if args.action == "list":
        print(json.dumps(occupied))
        return
    if args.action == "store":
        if args.code not in occupied:
            occupied.append(args.code)
    else:
        occupied = [code for code in occupied if not code.startswith(args.code)]
    args.state.write_text(json.dumps(occupied))
    print("OK")


if __name__ == "__main__":
    main()
