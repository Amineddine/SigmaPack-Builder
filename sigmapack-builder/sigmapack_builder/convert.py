from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

import yaml

from .utils import ensure_uuid, tactic_to_tag, technique_id_to_tag, today_iso


@dataclass
class TaggedAttack:
    tactic: Optional[str] = None
    technique_id: Optional[str] = None
    technique: Optional[str] = None


@dataclass
class TaggedRule:
    title: str
    id: Optional[str] = None
    description: str = ""
    status: str = "experimental"
    author: str = ""
    date: str = ""
    logsource: Dict[str, Any] = None
    detection: Dict[str, Any] = None
    attack: List[TaggedAttack] = None
    level: str = "medium"
    falsepositives: List[str] = None


def load_tagged_rules(path: str) -> List[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        doc = yaml.safe_load(f) or {}
    rules = doc.get("rules", [])
    if not isinstance(rules, list):
        raise ValueError("Input YAML must contain a top-level 'rules:' list.")
    return rules


def to_sigma_rule(tagged: Dict[str, Any], *, author: str) -> Dict[str, Any]:
    title = (tagged.get("title") or "").strip()
    if not title:
        raise ValueError("Rule is missing required field: title")

    rid = ensure_uuid(tagged.get("id"))
    status = (tagged.get("status") or "experimental").strip()
    description = (tagged.get("description") or "").strip()

    logsource = tagged.get("logsource") or {}
    detection = tagged.get("detection") or {}
    if not isinstance(logsource, dict):
        raise ValueError(f"logsource must be a mapping for rule '{title}'")
    if not isinstance(detection, dict):
        raise ValueError(f"detection must be a mapping for rule '{title}'")
    if "selection" not in detection:
        raise ValueError(f"detection.selection is required for rule '{title}'")
    detection = dict(detection)
    detection.setdefault("condition", "selection")

    # ATT&CK tags
    tags: List[str] = []
    attack_items = tagged.get("attack") or []
    if isinstance(attack_items, dict):
        attack_items = [attack_items]
    if isinstance(attack_items, list):
        for item in attack_items:
            if not isinstance(item, dict):
                continue
            tactic = item.get("tactic")
            if isinstance(tactic, str) and tactic.strip():
                ttag = tactic_to_tag(tactic)
                if ttag:
                    tags.append(ttag)

            tid = item.get("technique_id")
            if isinstance(tid, str) and tid.strip():
                tags.append(technique_id_to_tag(tid))

    # De-duplicate while preserving order
    seen = set()
    tags = [t for t in tags if not (t in seen or seen.add(t))]

    sigma: Dict[str, Any] = {
        "title": title,
        "id": rid,
        "status": status,
        "description": description,
        "author": author or tagged.get("author") or "",
        "date": tagged.get("date") or today_iso(),
        "logsource": logsource,
        "detection": detection,
    }

    fps = tagged.get("falsepositives")
    if isinstance(fps, list) and fps:
        sigma["falsepositives"] = fps

    level = tagged.get("level")
    if isinstance(level, str) and level.strip():
        sigma["level"] = level.strip().lower()

    if tags:
        sigma["tags"] = tags

    return sigma
