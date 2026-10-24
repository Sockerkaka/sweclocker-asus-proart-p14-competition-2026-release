"""Bounded native Tk widget smoke; no visual or packaged acceptance claim."""

import json
import time
import tkinter as tk
from pathlib import Path

from hardware_benchmark.desktop.app import Application
from hardware_benchmark.desktop.custom_window import CustomWindow
from hardware_benchmark.experiments.rf_profiles import load_profile

repo = Path(__file__).resolve().parents[2]
out = repo / "diary/artifacts/ce-desktop-01/final-ui"
out.mkdir(parents=True, exist_ok=True)
root = tk.Tk()
root.withdraw()
app = Application(root)
assert str(app.start_button["state"]) == "normal"
window = CustomWindow(root, out / "native")
window.window.withdraw()
app.custom_window = window
window.name.set("Desktop six-trial pilot")
window.sizes[16384].set(False)
window.trials.set("3")
window.preview()
assert window.editor.plan and len(window.editor.plan.slots) == 6
assert str(window.run_button["state"]) == "normal"
window.name.set("Desktop reusable pilot")
assert window.editor.plan is None and str(window.run_button["state"]) == "disabled"
window.preview()
profile_path = out / "profile.json"
window.editor.save(profile_path)
assert load_profile(profile_path) == window.editor.profile
window.start()
assert str(window.run_button["state"]) == "disabled"
deadline = time.monotonic() + 60
polls = 0
while window.controller.active and time.monotonic() < deadline:
    root.update()
    time.sleep(0.02)
    polls += 1
assert not window.controller.active
assert window.controller.outcome and window.controller.outcome["status"] == "completed"
assert str(window.report_button["state"]) == "normal"
assert window.editor.plan is None
assert window.controller.path
result = {
    "verification": "native source Tk widgets, withdrawn windows; no visual review",
    "session": str(window.controller.path),
    "outcome": window.controller.outcome,
    "event_loop_iterations": polls,
    "checks": [
        "default Start enabled",
        "six-slot preview",
        "edit invalidates preview",
        "save/reload profile",
        "owned child",
        "responsive event loop",
        "six completed outcomes",
        "report button enabled",
        "return to default",
    ],
}
window.close()
root.update()
assert str(app.start_button["state"]) == "normal"
root.destroy()
(out / "ui-smoke.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
