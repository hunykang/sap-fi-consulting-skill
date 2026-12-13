#!/usr/bin/env python3
"""Track changes in sources/ (your own notes/summaries) and log them for review.

It only records digests and a change log. It never rewrites references/*.md:
a consultant reviews the logged changes and updates references by PR.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def compute_digest(paths: list[Path], root: Path) -> dict[str, str]:
    digests: dict[str, str] = {}
    for p in sorted(paths):
        if p.is_file():
            key = p.relative_to(root).as_posix()
            digests[key] = hashlib.sha256(p.read_bytes()).hexdigest()[:12]
    return digests


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync SAP FI skill source manifest.")
    parser.add_argument("--sources-dir", type=Path, default=Path("sources"))
    parser.add_argument("--skill-dir", type=Path, default=Path("."))
    args = parser.parse_args()

    refs_dir = args.skill_dir / "references"
    refs_dir.mkdir(parents=True, exist_ok=True)

    source_files: list[Path] = []
    if args.sources_dir.exists():
        for ext in ("*.md", "*.txt", "*.json"):
            source_files.extend(args.sources_dir.rglob(ext))

    current = compute_digest(source_files, args.sources_dir)
    manifest_path = refs_dir / ".sync-manifest.json"
    previous: dict[str, str] = {}
    if manifest_path.exists():
        previous = json.loads(manifest_path.read_text(encoding="utf-8")).get("files", {})

    changed = [k for k, v in current.items() if previous.get(k) != v]
    removed = [k for k in previous if k not in current]
    if not changed and not removed and manifest_path.exists():
        print(f"No changes in {len(current)} tracked files.")
        return

    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    manifest = {
        "updated_at": now,
        "total_tracked_files": len(current),
        "changed_files": changed,
        "removed_files": removed,
        "files": current,
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    log_path = refs_dir / "SYNC_LOG.md"
    if not log_path.exists():
        log_path.write_text("# Reference Sync Log\n\n", encoding="utf-8")
    with log_path.open("a", encoding="utf-8") as f:
        f.write(f"## {now}\n")
        f.write(f"- Tracked files: {len(current)}\n")
        f.write(f"- Changed ({len(changed)}): {', '.join(changed) or 'None'}\n")
        f.write(f"- Removed ({len(removed)}): {', '.join(removed) or 'None'}\n")
        f.write("- Review required: update references/*.md by PR\n\n")

    print(f"Synced {len(current)} files. Changed: {len(changed)}, Removed: {len(removed)}")


if __name__ == "__main__":
    main()
