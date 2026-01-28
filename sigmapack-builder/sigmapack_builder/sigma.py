from __future__ import annotations

from typing import Any, Dict

import yaml


def dump_sigma_yaml(rule: Dict[str, Any]) -> str:
    # Sigma rules are YAML; keep it human-friendly.
    return yaml.safe_dump(
        rule,
        sort_keys=False,
        allow_unicode=True,
        width=120,
        default_flow_style=False,
    )
