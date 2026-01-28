from __future__ import annotations

import argparse
import sys
from pathlib import Path

from rich.console import Console
from rich.table import Table

from .builder import build_pack, validate_input

console = Console()


def cmd_build(args: argparse.Namespace) -> int:
    res = build_pack(
        input_path=args.input,
        output_dir=args.out,
        pack_name=args.pack_name,
        author=args.author,
    )
    console.print(f"[bold green]OK[/bold green] Wrote {res.rules_written} rule(s) to: {res.output_dir}")
    console.print(f"Pack index: {res.pack_index_path}")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    ok, errors = validate_input(args.input)
    if ok:
        console.print("[bold green]OK[/bold green] Input is valid.")
        return 0

    console.print("[bold red]Invalid input[/bold red]")
    for e in errors:
        console.print(f" - {e}")
    return 2


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="sigmapack", description="Convert ATT&CK-tagged rules into Sigma-like packs.")
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="Build a Sigma-like pack from tagged rules YAML.")
    b.add_argument("--input", required=True, help="Path to tagged rules YAML.")
    b.add_argument("--out", required=True, help="Output directory (will create rules/ and pack.yml).")
    b.add_argument("--pack-name", default="sigmapack", help="Pack name to embed in pack.yml.")
    b.add_argument("--author", default="unknown", help="Author to embed in generated rules.")
    b.set_defaults(func=cmd_build)

    v = sub.add_parser("validate", help="Validate the tagged rules YAML without writing output.")
    v.add_argument("--input", required=True, help="Path to tagged rules YAML.")
    v.set_defaults(func=cmd_validate)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
