"""Barksdale scenario pack tests."""

from __future__ import annotations

import json

from scenario.cli import main
from scenario.publish import load_entities


def test_load_entities_safe():
    ents = load_entities()
    assert len(ents) >= 4
    blob = json.dumps(ents).lower()
    assert "authorize" not in blob
    assert "destroyed" not in blob
    assert "hostile" not in blob


def test_publish_mock(capsys):
    code = main(["--target", "mock", "--pretty"])
    assert code == 0
    data = json.loads(capsys.readouterr().out)
    assert data["ok"] == data["count"]
    assert data["fail"] == 0
    assert "sealed" in data["faq"].lower()
