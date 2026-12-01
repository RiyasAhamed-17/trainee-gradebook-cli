import argparse
import sys

from gradebook import (
    GradebookError,
    load_file,
    add_record,
    list_records,
    summarise,
    save,
    load,
    fetch
)


STATE_FILE = "gradebook_data.json"


def build_parser():
    parser = argparse.ArgumentParser(prog="gradebook")
    sub = parser.add_subparsers(dest="command", required=True)

    p_load = sub.add_parser("load")
    p_load.add_argument("path")

    p_add = sub.add_parser("add")
    p_add.add_argument("name")
    p_add.add_argument("score", type=int)

    p_list = sub.add_parser("list")
    p_list.add_argument("--passing", action="store_true")

    sub.add_parser("report")

    p_fetch = sub.add_parser("fetch")
    p_fetch.add_argument("id", type=int)

    p_save = sub.add_parser("save-state")
    p_save.add_argument("--path", default=STATE_FILE)

    p_restore = sub.add_parser("load-state")
    p_restore.add_argument("--path", default=STATE_FILE)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "load":
            records = load_file(args.path)
            save(records, STATE_FILE)
            print(f"Loaded {len(records)} records")

        elif args.command == "add":
            records = load(STATE_FILE)
            record = add_record(records, args.name, args.score)
            save(records, STATE_FILE)
            print(f"Added: {record}")

        elif args.command == "list":
            records = load(STATE_FILE)
            for record in list_records(records, args.passing):
                print(record)

        elif args.command == "report":
            records = load(STATE_FILE)
            print(summarise(records))

        elif args.command == "fetch":
            result = fetch(args.id)
            print(result if result else "Unable to fetch record")

        elif args.command == "save-state":
            records = load(STATE_FILE)
            save(records, args.path)
            print("State saved successfully")

        elif args.command == "load-state":
            records = load(args.path)
            save(records, STATE_FILE)
            print(f"Restored {len(records)} records")

        return 0

    except GradebookError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    except FileNotFoundError:
        print("error: Record file not found", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())