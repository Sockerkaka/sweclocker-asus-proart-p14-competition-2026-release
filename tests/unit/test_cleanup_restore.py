"""Focused tests for the historical build-intermediate recovery helper."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

HELPER = Path(__file__).resolve().parents[2] / "docs/cleanup/restore-embedded-intermediates.py"
PAYLOAD = b"preserved intermediate"


@pytest.fixture
def recovery_case(tmp_path: Path) -> tuple[Path, Path, dict[str, str | int], Path]:
    repo = tmp_path / "repo"
    (repo / "dist").mkdir(parents=True)
    archive = repo / "dist/archive.zip"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("HardwareBenchmark/HardwareBenchmark.exe", b"prefix" + PAYLOAD + b"suffix")
    record: dict[str, str | int] = {
        "source_path": "dist/example/build/archive.pkg",
        "archive_path": "dist/archive.zip",
        "archive_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
        "zip_member": "HardwareBenchmark/HardwareBenchmark.exe",
        "offset": 6,
        "length": len(PAYLOAD),
        "sha256": hashlib.sha256(PAYLOAD).hexdigest(),
    }
    return repo, tmp_path / "manifest.json", record, tmp_path / "recovered"


def invoke(
    case: tuple[Path, Path, dict[str, str | int], Path],
    records: list[dict[str, str | int]],
    *extra: str,
) -> subprocess.CompletedProcess[str]:
    repo, manifest, _, _ = case
    manifest.write_text(json.dumps(records), encoding="utf-8")
    return subprocess.run(
        [
            sys.executable,
            "-B",
            str(HELPER),
            "--repo",
            str(repo),
            "--manifest",
            str(manifest),
            *extra,
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )


def test_recovery_is_verified_and_does_not_overwrite(
    recovery_case: tuple[Path, Path, dict[str, str | int], Path],
) -> None:
    _, _, record, output = recovery_case
    assert invoke(recovery_case, [record]).returncode == 0
    assert invoke(recovery_case, [record], "--restore-to", str(output)).returncode == 0
    restored = output / "dist/example/build/archive.pkg"
    assert restored.read_bytes() == PAYLOAD
    assert invoke(recovery_case, [record], "--restore-to", str(output)).returncode != 0
    assert restored.read_bytes() == PAYLOAD


def test_destination_inside_checkout_is_rejected(
    recovery_case: tuple[Path, Path, dict[str, str | int], Path],
) -> None:
    repo, _, record, _ = recovery_case
    assert invoke(recovery_case, [record], "--restore-to", str(repo / "new")).returncode != 0
    assert not (repo / "new").exists()


@pytest.mark.parametrize(
    "path", ["../bad", "a/../bad", "a/./bad", "a//bad", "C:/bad", "a\\..\\bad", "CON.txt"]
)
def test_unsafe_source_paths_are_rejected(
    recovery_case: tuple[Path, Path, dict[str, str | int], Path], path: str
) -> None:
    _, _, record, _ = recovery_case
    assert invoke(recovery_case, [{**record, "source_path": path}]).returncode != 0


@pytest.mark.parametrize("field", ["archive_sha256", "sha256"])
def test_bad_hashes_are_rejected(
    recovery_case: tuple[Path, Path, dict[str, str | int], Path], field: str
) -> None:
    _, _, record, _ = recovery_case
    assert invoke(recovery_case, [{**record, field: "0" * 64}]).returncode != 0


def test_duplicate_paths_and_out_of_bounds_slices_are_rejected(
    recovery_case: tuple[Path, Path, dict[str, str | int], Path],
) -> None:
    _, _, record, _ = recovery_case
    assert invoke(recovery_case, [record, record]).returncode != 0
    assert invoke(recovery_case, [{**record, "offset": 10000}]).returncode != 0
