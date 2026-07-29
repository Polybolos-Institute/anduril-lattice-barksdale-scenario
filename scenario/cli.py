"""CLI for Barksdale COP scenario inject."""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import List, Optional

from .client import LatticeClient
from .publish import load_entities, publish_all


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="scenario",
        description=(
            "Barksdale COP vignette for Lattice. Interoperability inject only. "
            "Engagement authority stays sealed."
        ),
    )
    p.add_argument("--target", choices=("mock", "live"), default="mock")
    p.add_argument("--mock-url", default="")
    p.add_argument("--auth-only", action="store_true")
    p.add_argument("--pretty", action="store_true")
    return p


def _start_embedded_mock():
    from pathlib import Path

    parents = Path(__file__).resolve().parents[2]
    for name in ("mock-lattice", "anduril-mock-lattice"):
        root = parents / name
        if root.is_dir():
            sys.path.insert(0, str(root))
            break
    from mock_lattice import STATE, start_background

    STATE.reset()
    httpd, _ = start_background(host="127.0.0.1", port=0)
    host, port = httpd.server_address[:2]
    return httpd, f"http://{host}:{port}"


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    httpd = None

    if args.target == "mock":
        if args.mock_url:
            endpoint = args.mock_url.replace("http://", "").replace("https://", "")
            os.environ.setdefault("LATTICE_ENDPOINT", endpoint)
        else:
            try:
                httpd, base = _start_embedded_mock()
            except Exception as exc:
                sys.stderr.write(f"[scenario] mock-lattice unavailable: {exc}\n")
                return 2
            os.environ["LATTICE_ENDPOINT"] = base.replace("http://", "")
        os.environ.setdefault("LATTICE_CLIENT_ID", "test-client-id")
        os.environ.setdefault("LATTICE_CLIENT_SECRET", "test-client-secret")
        os.environ.setdefault("LATTICE_ENV_TOKEN", "test-sandbox-token")

    client = LatticeClient()
    missing = client.missing_config()
    if missing:
        sys.stderr.write("[scenario] missing env: " + " ".join(missing) + "\n")
        return 1

    try:
        client.fetch_token()
        sys.stderr.write(f"[scenario] OAuth OK endpoint={client.host}\n")
        if args.auth_only:
            print(json.dumps({"ok": True, "endpoint": client.host}))
            return 0

        entities = load_entities()
        report = publish_all(client, entities)
        indent = 2 if args.pretty else None
        print(json.dumps(report, indent=indent))
        return 0 if report["fail"] == 0 else 1
    finally:
        if httpd is not None:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    raise SystemExit(main())
