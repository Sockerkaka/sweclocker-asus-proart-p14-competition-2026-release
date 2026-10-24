"""Native source-worker pilot, not a packaged or GUI verification."""

import json
import time
from pathlib import Path

from hardware_benchmark.experiments.rf_execution import read_manifest
from hardware_benchmark.experiments.rf_profiles import (
    create_profile,
    load_profile,
    resolve,
    save_profile,
)
from hardware_benchmark.experiments.rf_supervisor import RFSupervisor
from hardware_benchmark.reports.rf_validation import items, obj


def main() -> None:
    root = Path(__file__).resolve().parent / "verified"
    root.mkdir(exist_ok=False)
    profile_path = root / "profile.json"
    save_profile(create_profile("Native size repeatability", [1024, 4096], 3), profile_path)
    plan = resolve(load_profile(profile_path))
    (root / "preview.json").write_text(json.dumps(plan.wire(), indent=2), encoding="utf-8")
    supervisor = RFSupervisor()
    supervisor.start(
        plan,
        root / "native",
        "local Windows source worker",
        "private-revision-043 + CE-PROFILE-01/CE-RUN-01 working changes",
    )
    deadline = time.monotonic() + 120
    while supervisor.poll() is None:
        if time.monotonic() > deadline:
            supervisor.stop_now()
            raise RuntimeError("Pilot's external 120-second watchdog expired")
        time.sleep(0.1)
    manifest = read_manifest(root / "native")
    statuses = [obj(value)["status"] for value in items(manifest["outcomes"])]
    if statuses != ["ok"] * 6:
        raise RuntimeError(str(statuses))
    print(json.dumps({"evidence": str(root / "native"), "outcomes": statuses}))


if __name__ == "__main__":
    main()
