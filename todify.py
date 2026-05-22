#!/usr/bin/env python3
"""todify – a tiny CLI todo‑list manager.

Stores tasks in a JSON file located at ``~/.todify.json``.
Each task is a dict: {"id": int, "text": str, "done": bool}
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List, Dict

DATA_FILE = Path.home() / ".todify.json"


def load_tasks() -> List[Dict]:
    if not DATA_FILE.exists():
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("[error] Corrupted data file – resetting.", file=sys.stderr)
        return []


def save_tasks(tasks: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, sort_keys=True)


def next_id(tasks: List[Dict]) -> int:
    return max((t["id"] for t in tasks), default=0) + 1


def cmd_add(args: argparse.Namespace) -> None:
    tasks = load_tasks()
    task = {"id": next_id(tasks), "text": args.text, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['text']}")


def cmd_list(_: argparse.Namespace) -> None:
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for t in tasks:
        status = "✓" if t["done"] else "✗"
        print(f"[{status}] {t['id']}: {t['text']}")


def cmd_done(args: argparse.Namespace) -> None:
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == args.id:
            if t["done"]:
                print(f"Task #{args.id} is already completed.")
                return
            t["done"] = True
            save_tasks(tasks)
            print(f"Marked task #{args.id} as completed.")
            return
    print(f"[error] No task with id #{args.id}.")


def cmd_remove(args: argparse.Namespace) -> None:
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != args.id]
    if len(new_tasks) == len(tasks):
        print(f"[error] No task with id #{args.id}.")
        return
    save_tasks(new_tasks)
    print(f"Removed task #{args.id}.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todify", description="Simple CLI todo list manager")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Add a new task")
    add.add_argument("text", help="Task description")
    add.set_defaults(func=cmd_add)

    lst = sub.add_parser("list", help="List all tasks")
    lst.set_defaults(func=cmd_list)

    done = sub.add_parser("done", help="Mark a task as completed")
    done.add_argument("id", type=int, help="ID of the task to complete")
    done.set_defaults(func=cmd_done)

    rem = sub.add_parser("remove", help="Delete a task permanently")
    rem.add_argument("id", type=int, help="ID of the task to remove")
    rem.set_defaults(func=cmd_remove)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
