from __future__ import annotations

import re
import uuid
from datetime import date
from typing import Any, Dict, Iterable, List, Optional, Tuple


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text or "rule"


def ensure_uuid(rule_id: Optional[str]) -> str:
    if rule_id:
        # Accept UUID-like strings; otherwise keep as-is (Sigma allows strings).
        try:
            _ = uuid.UUID(rule_id)
            return str(rule_id)
        except Exception:
            return str(rule_id)
    return str(uuid.uuid4())


def today_iso() -> str:
    return date.today().isoformat()


def tactic_to_tag(tactic: str) -> str:
    # "Credential Access" -> "attack.credential_access"
    t = tactic.strip().lower()
    t = re.sub(r"[^a-z0-9]+", "_", t).strip("_")
    return f"attack.{t}" if t else ""


def technique_id_to_tag(technique_id: str) -> str:
    # "T1110.003" -> "attack.t1110.003" (Sigma often uses lowercase t)
    tid = technique_id.strip().lower()
    if not tid:
        return ""
    return f"attack.{tid}"
