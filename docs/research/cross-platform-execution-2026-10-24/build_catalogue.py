"""Regenerate research indices and validate internal consistency; no benchmarks."""
from pathlib import Path
import json
import math
import re

ROOT = Path(__file__).resolve().parent
DATE = "2026-10-24"


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def write(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def rows(name, prefix):
    return [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in read(name).splitlines() if line.startswith("| " + prefix)]


def refs(cell):
    return cell.split(",")


sources = []
for cells in rows("evidence-ledger.md", "S"):
    assert len(cells) == 5, cells
    sid, link, kind, inspection, limitation = cells
    match = re.fullmatch(r"\[([^]]+)\]\((https://[^)]+)\)", link)
    assert match, link
    sources.append(dict(id=sid, title=match[1], url=match[2], kind=kind,
                        inspection=inspection, scope_and_limit=limitation, accessed=DATE))

routes = []
for cells in rows("capability-matrix.md", "CP-"):
    assert len(cells) == 7, cells
    ident, route, controlled, candidates, conditions, evidence, source_ids = cells
    routes.append(dict(id=ident, route=route, status="documented_candidate_not_locally_verified",
                       controlled_entry=controlled, best_backend_candidates=candidates,
                       capability_conditions=conditions, required_placement_evidence=evidence,
                       source_ids=refs(source_ids), local_probe_result=None))

experiments = []
for cells in rows("testing-tracks.md", "CX-"):
    assert len(cells) == 6, cells
    ident, title, tracks, intervention, observable, source_ids = cells
    experiments.append(dict(id=ident, title=title, tracks=refs(tracks),
                            intervention=intervention, primary_observable=observable,
                            source_ids=refs(source_ids), status="proposed_not_executed"))

track_contracts = {
    "research_date": DATE,
    "common_admission": ["frozen_workload", "correctness_gate", "held_out_quality_gate",
                         "placement_evidence", "explicit_timing_boundary", "version_provenance"],
    "tracks": [
        {"id": "A", "name": "Controlled code", "lanes": ["primitive_or_block", "model_graph", "application"],
         "controls": ["checkpoint", "tokenizer", "input_schedule", "semantic_work", "batch",
                      "numerical_contract", "compilation_policy", "optimization_class", "residency_boundary"],
         "placement_lanes": ["strict_declared_target", "intentional_hybrid"],
         "interpretation": "Common implementation performance on each supported platform; not pure hardware",
         "missing_cell_policy": "retain_failure_reason_without_model_or_precision_substitution"},
        {"id": "B", "name": "Best supported backend", "lanes": ["B0", "B1"],
         "B0": "Same checkpoint and numerical contract; backend-specific implementation allowed",
         "B1": "Quality-qualified transformed artifact; transformation and calibration disclosed",
         "controls": ["task", "quality_gate", "service_objective", "resource_budget", "tuning_budget", "held_out_inputs"],
         "required_costs": ["conversion", "calibration", "compilation", "load", "cold", "warm", "sustained"],
         "interpretation": "Best found system configuration within the declared search budget",
         "missing_cell_policy": "retain_failures_and_rejected_candidates"}
    ],
    "aggregation": {"common_subset_required": True, "coverage_denominator_required": True,
                    "failed_runs_are_zero_throughput": False, "hardware_percentage_claim_without_counterfactuals": False}
}

record = {
    "schema_version": "1.0", "record_status": "blank_template_not_a_measurement", "run_id": None,
    "track": None, "lane": None, "experiment_ids": [], "route_id": None,
    "workload": {"model_family": None, "checkpoint_hash": None, "artifact_hash": None,
                 "tokenizer_hash": None, "dataset_split": None, "input_schedule_hash": None,
                 "batch": None, "shape_schedule": None, "prompt_tokens": None, "output_policy": None,
                 "state_semantics": None, "preprocessing": None, "logical_flops": None,
                 "padded_work_estimate": None, "bottleneck_transition_ids": [], "dataset_property_ids": []},
    "hardware": {"system_model": None, "cpu": None, "accelerator": None, "device_count": None,
                 "memory_topology": None, "physical_system_bytes": None, "device_local_bytes": None,
                 "interconnect": None, "numa_policy": None, "partition_or_virtualization": None,
                 "power_mode": None, "power_limit_w": None, "ac_or_battery": None, "thermal_start": None},
    "software": {"os_build": None, "process_architecture": None, "emulation": None,
                 "framework_build": None, "runtime": None, "provider_order": None,
                 "compiler": None, "kernel_libraries": None, "driver": None, "firmware": None,
                 "environment_digest": None, "flags": {}, "artifact_portability_mode": None},
    "precision": {"input": None, "weight_storage": None, "multiply": None, "accumulator": None,
                  "intermediate": None, "output": None, "quantization_scheme": None,
                  "calibration_hash": None, "fast_math": None, "effective_arithmetic_evidence": None},
    "placement": {"declared_devices": None, "observed_devices": None, "partition_report": None,
                  "internal_provider_report": None, "kernel_trace": None, "cpu_model_work": None,
                  "cpu_orchestration": None, "startup_substitution": None, "runtime_retries": None,
                  "offload": None, "boundary_tensor_bytes": None, "strict_probe_passed": None},
    "timing": {"boundary": None, "completion_method": None, "profiled": None, "cache_policy": None,
               "conversion_s": None, "calibration_s": None, "compilation_s": None, "load_s": None,
               "first_useful_result_s": None, "warm_latency_ms": None, "p50_ms": None, "p95_ms": None,
               "p99_ms": None, "throughput": None, "throughput_unit": None, "useful_throughput": None,
               "time_to_first_token_ms": None, "inter_token_latency_ms": None, "sustained_duration_s": None,
               "independent_runs": None, "requests": None, "confidence_interval": None, "raw_data_path": None},
    "resources": {"cpu_threads": None, "affinity": None, "concurrency": None, "peak_memory_bytes": None,
                  "memory_measurement_scope": None, "energy_j": None, "energy_boundary": None,
                  "energy_instrument": None, "energy_uncertainty": None, "idle_adjusted_energy_j": None},
    "quality": {"preservation_class": None, "metric": None, "baseline": None, "candidate": None,
                "margin": None, "confidence_interval": None, "correctness_pass": None, "quality_pass": None},
    "tuning": {"budget": None, "trials": None, "cost": None, "selection_dataset": None,
               "selected_configuration_hash": None, "rejected_candidates_log": None},
    "outcome": {"status": None, "failure_stage": None, "failure_reason": None, "coverage_denominator": None,
                "attribution_level": None, "counterfactual_run_ids": [], "limitations": []}
}

# Every number below is deliberately synthetic and mechanically checked.
times = {"H1_S1": 100, "H1_S2": 60, "H2_S1": 80, "H2_S2": 30}
examples = {
    "status": "synthetic_analytical_examples_not_measurements",
    "factorial": {"latency_ms": times,
                  "hardware_speedup_under_S1": 100 / 80, "hardware_speedup_under_S2": 60 / 30,
                  "software_speedup_on_H1": 100 / 60, "software_speedup_on_H2": 80 / 30,
                  "ratio_of_software_speedups": (80 / 30) / (100 / 60)},
    "compile_break_even": {"baseline_setup_s": 0, "candidate_setup_s": 30,
                           "baseline_request_s": 0.1, "candidate_request_s": 0.04,
                           "equal_total_time_requests": 500,
                           "interpretation": "Candidate is strictly faster only above 500 requests under this constant-cost model"},
    "fallback_amdahl": {"baseline_serial_fraction_cpu": 0.2, "accelerator_region_speedup": 4,
                        "result_speedup_without_extra_transfer": 2.5,
                        "extra_serial_transfer_fraction": 0.1, "result_with_extra_transfer": 2,
                        "assumption": "Serial normalized model; not an estimate from node counts"},
    "overlap": {"compute_interval_ms": [0, 10], "copy_interval_ms": [6, 14],
                "sum_event_durations_ms": 18, "union_elapsed_ms": 14,
                "interpretation": "Summed event duration overcounts elapsed time when events overlap"},
    "energy_boundary": {"configuration_A_board_j": 10, "configuration_A_other_system_j": 20,
                        "configuration_B_board_j": 15, "configuration_B_other_system_j": 5,
                        "configuration_A_total_j": 30, "configuration_B_total_j": 20,
                        "interpretation": "Board-only and whole-system rankings can reverse; additive components here are stipulated"}
}

write("source-index.json", sources)
write("capability-matrix.json", routes)
write("experiment-index.json", experiments)
write("track-contracts.json", track_contracts)
write("execution-record-template.json", record)
write("analytical-examples.json", examples)

assert len(sources) == 34 and len(routes) == 16 and len(experiments) == 16
source_ids = {s["id"] for s in sources}
assert len(source_ids) == len(sources)
for entries in (routes, experiments):
    assert len({r["id"] for r in entries}) == len(entries)
    for entry in entries:
        assert set(entry["source_ids"]) <= source_ids
assert all(x["status"] == "documented_candidate_not_locally_verified" for x in routes)
assert all(x["local_probe_result"] is None for x in routes)
assert all(x["status"] == "proposed_not_executed" for x in experiments)
assert all(set(x["tracks"]) <= {"A", "B", "B0", "B1"} for x in experiments)
assert record["quality"]["quality_pass"] is None and record["timing"]["warm_latency_ms"] is None
assert math.isclose(examples["factorial"]["ratio_of_software_speedups"], 1.6)
assert math.isclose((30 - 0) / (0.1 - 0.04), 500)
assert math.isclose(1 / (0.2 + 0.8 / 4), 2.5)
assert math.isclose(1 / (0.2 + 0.8 / 4 + 0.1), 2)
assert (10 - 0) + (14 - 6) == 18 and max(10, 14) - min(0, 6) == 14
assert examples["energy_boundary"]["configuration_A_total_j"] == 10 + 20
assert examples["energy_boundary"]["configuration_B_total_j"] == 15 + 5

# Write provisional summary so its README link is valid on the first build.
write("validation-summary.json", {"status": "pending"})
links_checked = 0
for path in ROOT.glob("*.md"):
    content = path.read_text(encoding="utf-8")
    for sid in re.findall(r"\bS\d{2}\b", content):
        assert sid in source_ids, (path.name, sid)
    for target in re.findall(r"\[[^]]*\]\(([^)]+)\)", content):
        if not target.startswith(("https://", "http://", "#")):
            assert (ROOT / target.split("#")[0]).exists(), (path.name, target)
            links_checked += 1
for path in ROOT.glob("*.json"):
    json.loads(path.read_text(encoding="utf-8"))
word_counts = {p.name: len(p.read_text(encoding="utf-8").split()) for p in ROOT.glob("*.md")}
summary = {"status": "passed", "research_date": DATE, "source_count": len(sources),
           "route_count": len(routes), "experiment_count": len(experiments),
           "local_links_checked": links_checked, "word_counts": word_counts,
           "checks": ["JSON parsing", "unique IDs and expected counts", "source-reference integrity",
                      "local file links", "track identifiers", "unmeasured status and null observations",
                      "synthetic example arithmetic"],
           "not_validated": ["external source truth or ongoing availability", "hardware capability",
                             "benchmark measurements", "statistical power", "complete execution-record schema"]}
write("validation-summary.json", summary)
print(json.dumps(summary, indent=2))
