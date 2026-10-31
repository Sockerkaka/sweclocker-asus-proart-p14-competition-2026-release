"""Verify or restore recorded PyInstaller slices from retained local ZIPs.

Restoration writes only to a new directory outside the source checkout. Historical
build folders are never changed. A failed batch can leave partial output there.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath
from typing import TypedDict, cast
from zipfile import ZipFile


class Record(TypedDict):
    source_path: str
    archive_path: str
    archive_sha256: str
    zip_member: str
    offset: int
    length: int
    sha256: str


FIELDS = frozenset(Record.__required_keys__)
HASH = re.compile(r"[0-9a-f]{64}\Z")
RESERVED = frozenset(
    {"CON", "PRN", "AUX", "NUL"}
    | {f"COM{i}" for i in range(1, 10)}
    | {f"LPT{i}" for i in range(1, 10)}
)


def safe_relative(value: object) -> PurePosixPath:
    if not isinstance(value, str) or not value or any(c in value for c in '\\:<>"|?*'):
        raise ValueError(f"Invalid path: {value!r}")
    parts = value.split("/")
    for part in parts:
        if (
            not part
            or part in (".", "..")
            or part.endswith((" ", "."))
            or any(ord(c) < 32 for c in part)
            or part.split(".", 1)[0].upper() in RESERVED
        ):
            raise ValueError(f"Invalid path: {value!r}")
    return PurePosixPath(value)


def read_records(path: Path) -> list[Record]:
    content: object = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(content, list) or not content:
        raise ValueError("Manifest must be a nonempty list")
    seen: set[str] = set()
    archive_hashes: dict[str, str] = {}
    for candidate in cast("list[object]", content):
        if not isinstance(candidate, dict):
            raise TypeError("Manifest record must be an object")
        raw = cast("dict[object, object]", candidate)
        if set(raw) != set(FIELDS):
            raise ValueError("Invalid manifest record fields")
        source = safe_relative(raw["source_path"]).as_posix().casefold()
        archive = safe_relative(raw["archive_path"]).as_posix().casefold()
        safe_relative(raw["zip_member"])
        if source in seen:
            raise ValueError("Duplicate output path")
        seen.add(source)
        for name in ("sha256", "archive_sha256"):
            value = raw[name]
            if not isinstance(value, str) or not HASH.fullmatch(value):
                raise ValueError("Invalid SHA-256")
        offset = raw["offset"]
        length = raw["length"]
        if type(offset) is not int or type(length) is not int or offset < 0 or length <= 0:
            raise ValueError("Invalid slice")
        item = cast("Record", raw)
        if archive in archive_hashes and archive_hashes[archive] != item["archive_sha256"]:
            raise ValueError("Inconsistent archive hash")
        archive_hashes[archive] = item["archive_sha256"]
    return cast("list[Record]", content)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument(
        "--restore-to", type=Path, help="New directory outside checkout; omit to verify"
    )
    parser.add_argument("--only", help="One exact source_path from the manifest")
    args = parser.parse_args()
    repo = args.repo.resolve(strict=True)
    records = read_records(args.manifest)
    if args.only:
        records = [item for item in records if item["source_path"] == args.only]
        if len(records) != 1:
            raise ValueError("--only must identify exactly one record")
    output: Path | None = None
    if args.restore_to:
        destination: Path = args.restore_to.resolve()
        if destination == repo or repo in destination.parents or destination.exists():
            raise ValueError("Restore destination must be a new directory outside the checkout")
        output = destination
    archive_cache: dict[Path, str] = {}
    for item in records:
        source = safe_relative(item["source_path"])
        archive = repo.joinpath(*safe_relative(item["archive_path"]).parts).resolve(strict=True)
        member = safe_relative(item["zip_member"])
        if repo not in archive.parents:
            raise ValueError("Archive escaped checkout")
        if archive not in archive_cache:
            with archive.open("rb") as f:
                archive_cache[archive] = hashlib.file_digest(f, "sha256").hexdigest()
        if archive_cache[archive] != item["archive_sha256"]:
            raise ValueError(f"Archive hash mismatch: {archive}")
        with ZipFile(archive) as z:
            data = z.read(member.as_posix())
        offset, length = item["offset"], item["length"]
        if offset + length > len(data):
            raise ValueError(f"Invalid slice: {source}")
        chunk = data[offset : offset + length]
        if hashlib.sha256(chunk).hexdigest() != item["sha256"]:
            raise ValueError(f"Slice hash mismatch: {source}")
        if output is not None:
            dest = output.joinpath(*source.parts)
            if not dest.resolve().is_relative_to(output):
                raise ValueError("Output escaped destination")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as f:
                f.write(chunk)
            with dest.open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != item["sha256"]:
                    raise ValueError(f"Output hash mismatch: {source}")
        print(f"OK {source}: {length} bytes sha256={item['sha256']}")
    print(f"Validated {len(records)} intermediates; restored {len(records) if output else 0}.")


if __name__ == "__main__":
    main()
