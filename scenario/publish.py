"""Load and publish Barksdale COP entities."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from .client import LatticeClient

ROOT = Path(__file__).resolve().parents[1]
ENTITIES_DIR = ROOT / "entities"

# Dispositions allowed in this public pack (no HOSTILE shoot narrative).
ALLOWED_DISPOSITIONS = {
    "DISPOSITION_FRIENDLY",
    "DISPOSITION_UNKNOWN",
    "DISPOSITION_NEUTRAL",
}


def load_entities(directory: Path = ENTITIES_DIR) -> List[Dict[str, Any]]:
    ents: List[Dict[str, Any]] = []
    for path in sorted(directory.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not data.get("entityId"):
            raise ValueError(f"invalid entity file: {path.name}")
        disp = (
            (data.get("milView") or {}).get("disposition")
            if isinstance(data.get("milView"), dict)
            else None
        )
        if disp and disp not in ALLOWED_DISPOSITIONS:
            raise ValueError(
                f"{path.name}: disposition {disp} not allowed in COP inject pack"
            )
        # Refuse destroy / engage flavored fields if someone adds them later.
        blob = json.dumps(data).lower()
        for banned in ("authorize", "destroyed", "engage", "apollonius", "roe"):
            if banned in blob:
                raise ValueError(f"{path.name}: banned token '{banned}'")
        ents.append(data)
    return ents


def publish_all(client: LatticeClient, entities: List[Dict[str, Any]]) -> Dict[str, Any]:
    ok = 0
    fail = 0
    results = []
    for ent in entities:
        r = client.put_entity(ent)
        results.append(
            {
                "entityId": r.entity_id,
                "ok": r.ok,
                "status_code": r.status_code,
                "error": r.error,
            }
        )
        if r.ok:
            ok += 1
        else:
            fail += 1
    return {
        "scenario": "barksdale-cop-vignette",
        "ok": ok,
        "fail": fail,
        "count": len(entities),
        "results": results,
        "faq": (
            "Engagement authority stays sealed. This pack is interoperability / "
            "COP inject only. No shoot-down / effector destroy path."
        ),
        "disclaimer": (
            "Synthetic COP picture near public Barksdale geography. "
            "Independent sample - not an Anduril product."
        ),
    }
