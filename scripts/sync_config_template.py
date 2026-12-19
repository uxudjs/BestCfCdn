"""Refresh only the legacy updater's public config.example.json copy."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sync_template(root=ROOT):
    source = root / "config" / "config.example.json"
    target = root / "config.example.json"
    if source.parent.is_symlink() or source.is_symlink() or target.is_symlink():
        raise ValueError("Expected regular template paths")
    data = source.read_bytes()
    template = json.loads(data.decode("utf-8-sig"))
    for name in ("GITHUB_SYNC_TOKEN", "WXPUSHER_APP_TOKEN", "CF_API_TOKEN"):
        value = template[name]
        if not isinstance(value, str) or (value and not value.startswith("your_")):
            raise ValueError(f"Use a placeholder for {name}")
    if not target.exists() or target.read_bytes() != data:
        target.write_bytes(data)


if __name__ == "__main__":
    sync_template()
