"""Build research catalogues and validate internal consistency, without ML runs."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
RESEARCH_END = "2026-10-25"


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def write(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def table_rows(name, prefix):
    return [[cell.strip() for cell in line.strip().strip("|").split("|")]
            for line in read(name).splitlines() if line.startswith("| " + prefix)]


def split_ids(value):
    return [] if value == "none" else value.split(",")


sources = []
for cells in table_rows("evidence-ledger.md", "S"):
    assert len(cells) == 5, cells
    sid, link, kind, inspection, scope = cells
    match = re.fullmatch(r"\[([^]]+)\]\((https://[^)]+)\)", link)
    assert match, link
    sources.append({"id": sid, "title": match[1], "url": match[2], "type": kind,
                    "inspection": inspection, "scope_and_limit": scope,
                    "research_window": ["2026-10-24", RESEARCH_END]})

modules = []
for cells in table_rows("core-suite.md", "BC-"):
    assert len(cells) == 5, cells
    ident, title, count, reason, source_ids = cells
    modules.append({"id": ident, "name": title, "tier": "core",
                    "required_case_groups": int(count), "retention_rationale": reason,
                    "source_ids": split_ids(source_ids), "status": "proposed_not_benchmarked"})

cases = []
for cells in table_rows("core-suite.md", "CC-"):
    assert len(cells) == 5, cells
    ident, module, title, contrast, observable = cells
    cases.append({"id": ident, "module_id": module, "name": title,
                  "contrast": contrast, "primary_output": observable,
                  "status": "proposed_not_benchmarked", "measured_cost_s": None,
                  "validated_coverage": None})

extensions = []
for prefix, tier in (("SX-", "specialist"), ("DX-", "distributed_or_topology")):
    for cells in table_rows("extensions.md", prefix):
        assert len(cells) == 6, cells
        ident, title, trigger, minimum, limit, source_ids = cells
        extensions.append({"id": ident, "name": title, "tier": tier,
                           "inclusion_trigger": trigger, "minimum_additional_test": minimum,
                           "quality_requirement_or_limit": limit,
                           "source_ids": split_ids(source_ids), "status": "proposed_not_benchmarked"})
qualification = {"id": "BQ-01", "name": "Time to learning quality", "tier": "qualification",
                 "required_for": ["training_efficiency", "optimizer_comparison", "effective_batch_learning_claim"],
                 "source_ids": ["S08", "S09"], "status": "proposed_not_benchmarked"}

transitions = []
for cells in table_rows("coverage-map.md", "BT-"):
    assert len(cells) == 5, cells
    ident, mechanism, level, owners, scope = cells
    transitions.append({"transition_id": ident, "mechanism": mechanism, "planned_level": level,
                        "owner_ids": split_ids(owners), "scope_and_limit": scope,
                        "evidence_status": "candidate", "observed": None})
properties = []
for cells in table_rows("coverage-map.md", "DP-"):
    assert len(cells) == 5, cells
    ident, category, core, extension, scope = cells
    properties.append({"property_id": ident, "category": category, "core_owner_ids": split_ids(core),
                       "extension_owner_ids": split_ids(extension), "scope_and_limit": scope,
                       "evidence_status": "candidate", "observed": None})

catalogue = {"schema_version": "1.0", "research_end": RESEARCH_END,
             "status": "candidate_suite_not_empirically_minimized",
             "core_modules": modules, "extensions": extensions, "qualification": qualification,
             "planning_caps_not_runtime_predictions": {"smoke_execution_minutes_per_route": 15,
                                                        "screening_execution_minutes_per_route": 90},
             "release_requirements": ["artifact_and_data_pins", "reference_correctness", "task_quality_gates",
                                      "placement_and_timing_controls", "pilot_cost_and_variance",
                                      "deletion_and_holdout_analysis_or_candidate_label"]}
coverage = {"status": "candidate_mapping_not_measured_coverage", "transitions": transitions,
            "dataset_properties": properties}

record = {
    "schema_version": "1.0", "record_status": "blank_template_not_a_measurement",
    "run_id": None, "suite_revision": None, "module_id": None, "case_id": None,
    "track": None, "lane": None, "execution_record_path": None,
    "platform": {"hardware": None, "backend": None, "software_digest": None,
                 "power_mode": None, "memory_topology": None, "actual_placement": None},
    "workload": {"model_hash": None, "data_hash": None, "generator_version": None, "seed": None,
                 "shape": None, "batch": None, "precision_contract": None,
                 "natural_or_synthetic": None, "baseline_or_stress": None,
                 "dataset_properties": {}, "comparison_invariants": [], "intervention": None},
    "correctness_and_quality": {"result_type": None, "reference": None,
                                "numerical_tolerance": None, "numerical_pass": None,
                                "task_metric": None, "task_margin": None, "task_quality_pass": None,
                                "learning_target": None, "learning_target_reached": None},
    "cost": {"preparation_s": None, "shared_setup_group": None, "shared_setup_s": None,
             "conversion_s": None, "compile_s": None, "quality_evaluation_s": None,
             "measurement_s": None, "profiling_s": None, "total_wall_s": None,
             "peak_memory_bytes": None, "artifact_bytes": None, "energy_j": None, "energy_boundary": None},
    "observations": {"timing_boundary": None, "latency_ms": None, "throughput": None,
                     "throughput_unit": None, "raw_data": None, "independent_runs": None,
                     "confidence_interval": None, "signature_features": {},
                     "response_ratios": {}, "transition_evidence": [], "profile_path": None},
    "coverage": {"candidate_mechanisms": [], "exercised_mechanisms": [], "exposed_mechanisms": [],
                 "intervention_supported_mechanisms": [], "not_established": []},
    "selection_validation": {"split": None, "held_out_platform_group": None,
                             "held_out_input_regime": None, "redundancy_partner": None,
                             "prediction_error": None, "missed_failure": None,
                             "decision_reversal": None, "deletion_accepted": None},
    "outcome": {"status": None, "failure_reason": None, "budget_censored": None, "limitations": []}
}


def exact_cover(candidates, required):
    """Exact small binary set cover with additive synthetic costs; no shared costs."""
    best = None
    for count in range(len(candidates) + 1):
        for selected in combinations(candidates, count):
            covered = set().union(*(set(c["covers"]) for c in selected))
            if not set(required) <= covered:
                continue
            ids = sorted(c["id"] for c in selected)
            key = (sum(c["cost_units"] for c in selected), len(ids), ids)
            if best is None or key < best[0]:
                best = (key, ids)
    return None if best is None else {"cost_units": best[0][0], "selected_ids": best[1]}


def greedy_cover(candidates, required):
    remaining = set(required)
    selected = []
    while remaining:
        eligible = [c for c in candidates if set(c["covers"]) & remaining]
        if not eligible:
            return None
        choice = min(eligible, key=lambda c: (-len(set(c["covers"]) & remaining) / c["cost_units"], c["id"]))
        selected.append(choice)
        remaining -= set(choice["covers"])
    return {"cost_units": sum(c["cost_units"] for c in selected),
            "selected_ids": sorted(c["id"] for c in selected)}


required = ["dispatch", "dense", "state", "irregular", "input", "branch"]
toy = [
    {"id": "toy-language", "cost_units": 5, "covers": ["dense", "state"]},
    {"id": "toy-vision", "cost_units": 4, "covers": ["dense", "input"]},
    {"id": "toy-embedding", "cost_units": 3, "covers": ["irregular"]},
    {"id": "toy-trees", "cost_units": 3, "covers": ["branch"]},
    {"id": "toy-probes", "cost_units": 2, "covers": ["dispatch", "dense"]},
    {"id": "toy-combined", "cost_units": 7, "covers": ["state", "input", "irregular"]},
]
exact = exact_cover(toy, required)
greedy = greedy_cover(toy, required)
example = {"status": "invented_coverage_and_costs_not_benchmark_measurements",
           "scope": "Simple additive binary coverage only; omits evidence roles, pair dependencies and shared setup",
           "required_mechanisms": required, "candidates": toy, "exact_solution": exact,
           "greedy_solution": greedy, "all_candidates_cost_units": sum(c["cost_units"] for c in toy),
           "first_five_candidates_cost_units": sum(c["cost_units"] for c in toy[:5]),
           "interpretation": "Optimality holds only for this invented finite model; no core-suite minimality claim"}

write("suite-catalogue.json", catalogue)
write("case-index.json", cases)
write("coverage-map.json", coverage)
write("source-index.json", sources)
write("pilot-record-template.json", record)
write("selection-example.json", example)

assert len(modules) == 6 and len(cases) == 17 and len(sources) == 31
assert len(extensions) == 16 and len(transitions) == 32 and len(properties) == 11
for entries, key in ((modules, "id"), (cases, "id"), (sources, "id"), (extensions, "id"),
                     (transitions, "transition_id"), (properties, "property_id")):
    assert len({entry[key] for entry in entries}) == len(entries)
source_ids = {x["id"] for x in sources}
module_ids = {x["id"] for x in modules}
owner_ids = module_ids | {x["id"] for x in extensions} | {"BQ-01"}
counts = Counter(c["module_id"] for c in cases)
assert set(counts) == module_ids
for module in modules:
    assert counts[module["id"]] == module["required_case_groups"]
for entry in modules + extensions + [qualification]:
    assert set(entry["source_ids"]) <= source_ids
assert Counter(x["tier"] for x in extensions) == {"specialist": 10, "distributed_or_topology": 6}
for entry in transitions:
    assert set(entry["owner_ids"]) <= owner_ids
    assert entry["planned_level"] in {"core", "partial", "extension", "qualification"}
    assert entry["observed"] is None and entry["evidence_status"] == "candidate"
for entry in properties:
    assert set(entry["core_owner_ids"]) <= module_ids
    assert set(entry["extension_owner_ids"]) <= owner_ids - module_ids

atlas = (ROOT.parent / "bottleneck-transitions-2026-10-23" / "transition-atlas.md").read_text(encoding="utf-8")
taxonomy = (ROOT.parent / "dataset-properties-2026-10-24" / "property-taxonomy.json").read_text(encoding="utf-8")
assert {x["transition_id"] for x in transitions} == set(re.findall(r"BT-\d{2}", atlas))
assert {x["property_id"] for x in properties} == set(re.findall(r"DP-\d{2}", taxonomy))
assert all(c["measured_cost_s"] is None and c["validated_coverage"] is None for c in cases)
assert record["correctness_and_quality"]["task_quality_pass"] is None
assert exact["cost_units"] == 12 and exact["selected_ids"] == ["toy-combined", "toy-probes", "toy-trees"]
assert greedy["cost_units"] >= exact["cost_units"]
assert exact_cover(toy, required + ["unavailable"]) is None
assert greedy_cover(toy, required + ["unavailable"]) is None
assert exact_cover([], []) == {"cost_units": 0, "selected_ids": []}
assert 8 * 16384 * 64 * 4 == 32 * 1024 * 1024

write("validation-summary.json", {"status": "pending"})
links_checked = 0
for path in ROOT.glob("*.md"):
    text = path.read_text(encoding="utf-8")
    for sid in re.findall(r"\bS\d{2}\b", text):
        assert sid in source_ids, (path.name, sid)
    for ident in re.findall(r"\b(?:BC|SX|DX|BQ)-\d{2}\b", text):
        assert ident in owner_ids, (path.name, ident)
    for target in re.findall(r"\[[^]]*\]\(([^)]+)\)", text):
        if not target.startswith(("https://", "http://", "#")):
            assert (ROOT / target.split("#")[0]).exists(), (path.name, target)
            links_checked += 1
for path in ROOT.glob("*.json"):
    json.loads(path.read_text(encoding="utf-8"))
word_counts = {p.name: len(p.read_text(encoding="utf-8").split()) for p in ROOT.glob("*.md")}
summary = {"status": "passed", "research_end": RESEARCH_END,
           "core_module_count": len(modules), "application_family_count": len(modules) - 1,
           "required_case_group_count": len(cases), "specialist_pack_count": 10,
           "distributed_topology_pack_count": 6, "qualification_track_count": 1,
           "source_count": len(sources), "transition_mapping_count": len(transitions),
           "property_mapping_count": len(properties), "local_links_checked": links_checked,
           "word_counts": word_counts,
           "checks": ["JSON parsing", "unique identifiers and expected counts", "case counts per module",
                      "source and owner references", "complete prior transition/property ID coverage",
                      "local file links", "unmeasured states and null observations",
                      "exact synthetic selector solution and infeasible/empty cases", "embedding memory arithmetic"],
           "not_validated": ["source truth or external link availability", "hardware execution",
                             "empirical redundancy", "quality margins", "runtime cost", "global minimality"]}
write("validation-summary.json", summary)
print(json.dumps(summary, indent=2))
