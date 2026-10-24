# Testing the installed package

From the repository root, use the project environment:

```powershell
python -m pip install -e ".[dev]"
python -m pytest -q
python -m pyright
python -m ruff check .
python -m ruff format --check .
```

On Windows, `& .\.venv\Scripts\python.exe` can replace `python`. Tests import the editable package from `src/hardware_benchmark/`.

## Organization

- `unit/`: discovery helpers/parsers/collectors, hardware report validation, benchmark
  configuration, measurements, checksums, and JSON persistence.
- `integration/`: simulated multi-component discovery and discovery -> tiny CPU workload
  -> JSON/CLI flows. OS/subprocess boundaries are mocked; no foreign OS tools are required.
- `support/`: shared simulated command responses.
- `data/`: larger sample responses. Small cases live beside their tests.
- `conftest.py`: small shared fixtures only.

Run one area with `python -m pytest tests/unit/test_cpu_benchmark.py -q`, or select
by name with `python -m pytest -k checksum -q`. Parameterized cases report their
individual inputs. `pytest.raises` means the exception is the expected behavior.

The suite checks deterministic seeds, allocation limits before allocation, non-finite
values, immutable sample ownership, exact timing boundaries with a mocked clock, output
validation, partial discovery failure, strict JSON round trips, and CLI exit behavior.
It does not assert performance thresholds. Live benchmarking is an explicit user action.

The [archived notebook](../docs/history/notebooks/README.md) is historical material;
it is not executed, extracted, or refreshed by the test workflow.

## Saved report export (M1)

Reader/validator tests cover schema invariants, timing/checksum consistency, bounded
parsing, no coercion, invalid JSON, and filesystem errors. Markdown golden files preserve
human-facing wording and escaping. Export integration tests prohibit benchmark/discovery
calls and verify stdout, exclusive output creation, exit codes, and unchanged input.
See [fixture provenance and the contract-to-case map](data/reports/README.md).

```powershell
python -m pytest tests/unit/test_report_fixtures.py tests/unit/test_run_report_validation.py tests/unit/test_report_reader.py tests/unit/test_report_markdown.py tests/integration/test_report_export.py -q
```

Native fixture values are observations, not performance thresholds. Error and partial
discovery fixtures are labeled simulations. Inspect intentional output changes before
updating a golden Markdown file; do not regenerate goldens just to silence a failure.

## Convenient local execution

VS Code's project settings already enable pytest for `tests/`. With the Python extension
and project environment selected, use the Testing panel to discover, run, or debug tests.
The terminal commands above remain the editor-independent source of truth.

Keep tests focused on behavior and acceptance requirements. Fixture provenance belongs
in its README; tests should not depend on a particular prose sentence or Git revision
appearing there. Native-device and long performance checks should remain explicit opt-in
work when introduced. No CI workflow or additional test framework is required by this cleanup.
