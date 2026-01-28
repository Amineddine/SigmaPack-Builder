from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Tuple

import yaml
from rich.console import Console

from .convert import load_tagged_rules, to_sigma_rule
from .sigma import dump_sigma_yaml
from .utils import slugify


console = Console()


@dataclass
class BuildResult:
    rules_written: int
    output_dir: str
    pack_index_path: str


def build_pack(
    *,
    input_path: str,
    output_dir: str,
    pack_name: str,
    author: str,
) -> BuildResult:
    rules = load_tagged_rules(input_path)

    out = Path(output_dir)
    rules_dir = out / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)

    pack_index: Dict[str, Any] = {
        "pack": {
            "name": pack_name,
            "author": author,
        },
        "rules": [],
    }

    written = 0
    for r in rules:
        sigma_rule = to_sigma_rule(r, author=author)
        filename = f"{slugify(sigma_rule['title'])}.yml"
        rule_path = rules_dir / filename
        rule_path.write_text(dump_sigma_yaml(sigma_rule), encoding="utf-8")
        written += 1

        pack_index["rules"].append(
            {
                "title": sigma_rule["title"],
                "id": sigma_rule["id"],
                "path": f"rules/{filename}",
            }
        )

    pack_path = out / "pack.yml"
    pack_path.write_text(
        yaml.safe_dump(pack_index, sort_keys=False, allow_unicode=True, width=120),
        encoding="utf-8",
    )

    return BuildResult(rules_written=written, output_dir=str(out), pack_index_path=str(pack_path))


def validate_input(input_path: str) -> Tuple[bool, List[str]]:
    errors: List[str] = []
    try:
        rules = load_tagged_rules(input_path)
        for i, r in enumerate(rules):
            try:
                _ = to_sigma_rule(r, author="validator")
            except Exception as e:
                errors.append(f"Rule #{i+1}: {e}")
    except Exception as e:
        errors.append(str(e))

    return (len(errors) == 0, errors)
