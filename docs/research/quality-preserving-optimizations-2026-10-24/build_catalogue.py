"""Build research indexes and check references/arithmetic; no ML workload is run.

Standard library only. Markdown tables remain the editable source of truth.
This is a structural/analytical check, not a full schema or quality validator.
"""
from pathlib import Path
import json
import math
import re

ROOT = Path(__file__).resolve().parent
DATE = "2026-10-24"


def write_json(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def table_rows(name, prefix, columns):
    rows = []
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        if line.startswith("| " + prefix):
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            assert len(parts) == columns, (name, line)
            rows.append(parts)
    return rows


def ids(prefix, numbers):
    return [f"{prefix}-{n:02d}" for n in numbers]


sources = []
for sid, link, inspection, supports, limit in table_rows("evidence-ledger.md", "S", 5):
    match = re.fullmatch(r"\[([^]]+)\]\((https://[^)]+)\)", link)
    assert match, link
    sources.append({"id": sid, "title": match[1], "url": match[2],
                    "accessed": DATE, "inspection": inspection,
                    "supports": supports, "applicability_limit": limit,
                    "independently_replicated": False})
assert len(sources) == 38
source_ids = {s["id"] for s in sources}
assert len(source_ids) == 38
write_json("source-index.json", {"research_cutoff": DATE, "sources": sources})

# Mappings are hypotheses for local testing, not claims of observed transitions.
maps = {
    1: ([2, 5, 8], [4, 9], [1]),
    2: ([1, 5, 23], [4, 6, 9], [2]),
    3: ([8, 18, 21], [4, 9], [3]),
    4: ([9], [4, 9], [4]),
    5: ([3, 9], [4, 8], [4]),
    6: ([14, 15], [2, 4], [5]),
    7: ([14, 15, 19], [2, 4, 8], [5]),
    8: ([18, 21], [4, 6, 9], [6]),
    9: ([16, 17, 18, 19], [4, 6, 9], [6]),
    10: ([17, 22, 30, 31], [6, 7, 8, 9], [7]),
    11: ([2, 18, 21, 30], [10, 11], [8]),
    12: ([2, 18, 21, 30], [10, 11], [8]),
    13: ([2, 5, 6, 32], [2, 4, 9, 10, 11], [9]),
    14: ([2, 5, 32], [2, 4, 9, 10, 11], [9]),
    15: ([6, 7, 9], [4, 8, 10], [10]),
    16: ([6, 7, 9], [4, 8, 10], [10]),
    17: ([10, 15], [4, 10, 11], [11]),
    18: ([2, 4, 5, 32], [1, 9], [12]),
    19: ([18, 21], [2, 10], [13]),
    20: ([28, 29], [6, 10], [14]),
    21: ([3, 27], [2, 3, 8, 10], [15]),
    22: ([26], [1, 2, 5, 8, 10], [15]),
    23: ([25], [10], [15]),
    24: ([24], [1, 2, 3, 10], [15]),
}
catalogue = []
for name, claim, prerequisites, quality, overhead, evidence in table_rows("evidence-tables.md", "QO-", 6):
    oid, title = name.split(" ", 1)
    refs = sorted(set(re.findall(r"\[(S\d{2})\b", evidence)))
    assert refs and set(refs) <= source_ids
    bt, dp, qx = maps[int(oid[-2:])]
    catalogue.append({"id": oid, "name": title, "preservation_claim": claim,
                      "prerequisites_and_favorable_regime": prerequisites,
                      "quality_effects_and_checks": quality,
                      "overhead_and_failure_probes": overhead,
                      "failure_probe_status": "Synthesis; not all probes are source-observed failures",
                      "sources": refs, "transition_ids": ids("BT", bt),
                      "dataset_property_ids": ids("DP", dp),
                      "protocol_ids": ids("QX", qx) + ["QX-16"],
                      "local_evaluation_status": "not_measured",
                      "universal_speedup": None})
assert len(catalogue) == 24
assert len({r["id"] for r in catalogue}) == 24
write_json("optimization-catalogue.json", {"schema_version": "0.1", "research_cutoff": DATE,
           "status": "research_catalogue_not_benchmark_results", "optimizations": catalogue})

protocol_text = (ROOT / "experiments.md").read_text(encoding="utf-8")
protocols = [{"id": m[1], "title": m[2], "status": "proposed_not_executed",
              "optimization_ids": [r["id"] for r in catalogue if m[1] in r["protocol_ids"]]}
             for m in re.finditer(r"^## (QX-\d{2}) — (.+)$", protocol_text, re.MULTILINE)]
assert len(protocols) == 16
write_json("experiment-index.json", {"research_cutoff": DATE, "protocols": protocols})

record = {
    "schema_version": "0.1", "record_id": None, "status": "not_measured",
    "allowed_statuses": ["qualified_win", "qualified_tradeoff", "quality_regression",
                         "performance_regression", "correctness_failure", "inconclusive",
                         "unsupported", "not_measured"],
    "optimization_ids": [], "protocol_ids": [], "source_ids": [],
    "comparison": {"question": None, "comparison_view": None,
                   "allowed_views": ["matched_execution", "matched_resources", "matched_service_target", "lifecycle"],
                   "baseline": {"model": None, "checkpoint_hash": None, "configuration_hash": None},
                   "candidate": {"model": None, "checkpoint_hash": None, "configuration_hash": None},
                   "changed_factors": [], "controlled_factors": [],
                   "baseline_feasible": None, "candidate_feasible": None,
                   "preservation_class": None, "guarantee_boundary_and_assumptions": None},
    "data": {"dataset_revision": None, "subset_hash": None, "profile_path": None,
             "property_ids": [], "calibration_split": None, "tuning_split": None,
             "final_test_split": None, "leakage_check": None, "tokenizer_revision": None,
             "input_length_distribution": None, "actual_output_length_distribution": None,
             "sampling_and_augmentation": None},
    "system": {"device_skus": [], "device_count": None, "memory_topology": None,
               "interconnect": None, "host_ram_bytes": None, "power_mode": None,
               "software_versions": {}, "kernel_backend": None, "precision_recipe": None,
               "thermal_conditions": None, "cloud_instance_and_sharing": None},
    "correctness": {"tests": [], "reference_dtype": None, "absolute_tolerance": None,
                    "relative_tolerance": None, "forward_error": None, "gradient_error": None,
                    "cache_or_sampler_checks": None, "passed": None},
    "quality_gates": [{"metric": None, "direction": None, "primary": None,
                       "required": None, "subgroup": None, "margin": None,
                       "margin_unit": None, "preregistered_at": None,
                       "baseline_score": None, "candidate_score": None,
                       "difference_candidate_minus_baseline": None,
                       "confidence_level": None, "interval_method": None,
                       "difference_interval": None, "pairing": None,
                       "independent_sampling_unit": None, "sample_size": None,
                       "training_seeds": None, "multiplicity_policy": None,
                       "evaluator_revision": None, "decision": "not_measured"}],
    "performance": {"batch_and_concurrency": None, "offered_load": None,
                    "slo_definition": None, "cold_or_warm": None,
                    "warmup_policy": None, "timing_boundary": None,
                    "synchronization_policy": None, "repetitions": None,
                    "randomized_run_order": None, "total_wall_seconds": None,
                    "latency_quantiles_seconds": None, "goodput_per_second": None,
                    "useful_throughput_per_second": None, "raw_output_tokens": None,
                    "draft_tokens_attempted": None, "target_tokens_committed": None,
                    "flops_convention_and_estimate": None, "peak_memory_by_tier_bytes": None,
                    "energy_joules": None, "energy_boundary": None,
                    "cost_currency_and_basis": None, "time_to_quality_seconds": None,
                    "target_attained": None, "censoring_budget_seconds": None},
    "lifecycle": {"conversion_seconds": None, "calibration_seconds": None,
                  "retraining_or_distillation_seconds": None, "index_build_seconds": None,
                  "compilation_seconds": None, "tuning_budget": None,
                  "checkpoint_and_recovery_seconds": None, "deployment_horizon_calls": None,
                  "break_even_calls": None},
    "outcomes": {"offered_requests": None, "completed_requests": None,
                 "timeouts": None, "rejections": None, "invalid_outputs": None,
                 "retries": None, "ooms": None, "numerical_failures": None,
                 "failed_training_runs": None},
    "attribution": {"transition_ids": [], "phase_timings": None,
                    "actual_kernel_dispatch": None, "alternative_explanations": [],
                    "ablation_evidence": None},
    "decision": {"all_required_quality_gates_pass": None, "performance_objective_met": None,
                 "sustained_validation_complete": None, "rationale": None,
                 "scope_and_exclusions": None},
    "artifacts": {"raw_logs": [], "outputs_or_predictions": [], "config_files": [],
                  "hashes": {}, "analysis_script": None}
}
write_json("evaluation-record-template.json", record)


def quality_decision(low, high, margin):
    """Illustrative strict gate, higher is better; does not calculate a CI."""
    assert low <= high and margin >= 0
    if low > -margin:
        return "pass"
    if high < -margin:
        return "fail"
    return "inconclusive"


examples = {
    "status": "hypothetical_analytical_examples_not_measurements",
    "setup": {"preparation_seconds": 120, "baseline_seconds_per_call": .020,
              "candidate_seconds_per_call": .012,
              "break_even_calls": 120 / (.020 - .012),
              "horizons": [{"calls": n, "baseline_seconds": n * .020,
                            "candidate_seconds": 120 + n * .012} for n in [1000, 100000]]},
    "speculation": {"assumption": "constant baseline target-step cost; no concurrency model",
                    "baseline_ms_per_token": 10, "cycle_ms": 30,
                    "cases": [{"committed_tokens_per_cycle": a, "speedup": a * 10 / 30} for a in [4, 2]]},
    "amdahl": {"optimized_fraction": .3, "stage_speedup": 4,
               "total_speedup": 1 / (.7 + .3 / 4)},
    "cascade": {"cheap_ms": 20, "fallback_ms": 100,
                "break_even_fallback_fraction": (100 - 20) / 100,
                "quality_preservation_established": False},
    "energy": {"baseline_joules": 250 * 10, "candidate_joules": 320 * 7},
    "quality_gate": {"unit": "percentage_points", "margin": .5,
                     "intervals_are": "illustrative_inputs_not_estimated_from_data",
                     "cases": [{"interval": [lo, hi], "decision": quality_decision(lo, hi, .5)}
                               for lo, hi in [(-.4, .1), (-.8, .1), (-1.2, -.7)]]},
    "separate_source_derived_arithmetic": {
        "source_id": "S27", "status": "calculated_from_published_table_not_local_measurement",
        "batch_4_speedup": 11.10 / 15.54, "batch_16_speedup": 19.35 / 15.74,
        "f1_difference_percentage_points": 86.49 - 86.93}
}
assert math.isclose(examples["setup"]["break_even_calls"], 15000)
assert examples["setup"]["horizons"][0]["candidate_seconds"] == 132
assert examples["setup"]["horizons"][1]["candidate_seconds"] == 1320
assert examples["speculation"]["cases"][0]["speedup"] > 1
assert examples["speculation"]["cases"][1]["speedup"] < 1
assert [x["decision"] for x in examples["quality_gate"]["cases"]] == ["pass", "inconclusive", "fail"]
assert quality_decision(-.5, .1, .5) == "inconclusive"
assert math.isclose(examples["separate_source_derived_arithmetic"]["f1_difference_percentage_points"], -.44)
write_json("analytical-examples.json", examples)

# Referential checks against previous research catalogues.
properties = json.loads((ROOT.parent / "dataset-properties-2026-10-24" / "property-taxonomy.json").read_text(encoding="utf-8"))
known_dp = {p["id"] for p in properties["properties"]}
atlas = (ROOT.parent / "bottleneck-transitions-2026-10-23" / "transition-atlas.md").read_text(encoding="utf-8")
known_bt = set(re.findall(r"BT-\d{2}", atlas))
known_qx = {p["id"] for p in protocols}
for row in catalogue:
    assert set(row["transition_ids"]) <= known_bt
    assert set(row["dataset_property_ids"]) <= known_dp
    assert set(row["protocol_ids"]) <= known_qx

# Resolve local Markdown file links. URLs are checked for syntax, not availability.
for path in ROOT.glob("*.md"):
    content = path.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
        if target.startswith(("https://", "http://", "#")):
            continue
        assert (path.parent / target.split("#")[0]).exists(), (path.name, target)
    for sid in re.findall(r"\bS\d{2}\b", content):
        assert sid in source_ids, (path.name, sid)

for path in ROOT.glob("*.json"):
    json.loads(path.read_text(encoding="utf-8"))
assert record["status"] == "not_measured"
assert record["decision"]["all_required_quality_gates_pass"] is None

counts = {p.name: len(p.read_text(encoding="utf-8").split()) for p in ROOT.glob("*.md")}
result = {"checks": "passed", "optimizations": len(catalogue), "sources": len(sources),
          "protocols": len(protocols), "word_counts_whitespace": counts,
          "limitations": ["No ML benchmark executed", "No full JSON Schema validation",
                          "External URL availability not checked by this script",
                          "Statistical intervals are illustrative, not estimated"]}
write_json("validation-summary.json", result)
print(json.dumps(result, indent=2))
