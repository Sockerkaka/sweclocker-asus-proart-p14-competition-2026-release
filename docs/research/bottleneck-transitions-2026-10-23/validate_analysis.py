"""Reproduce hypothetical calculations and validate this research package.

Python standard library only. No network, models, benchmarks, or dependencies.
Run from any directory: python /absolute/path/to/validate_analysis.py
"""

import json
import math
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parent
GIB = 2**30


def examples():
    params, layers, kv_heads, head_dim, kv_bytes = 8_000_000_000, 32, 8, 128, 2
    kv_per_token = 2 * layers * kv_heads * head_dim * kv_bytes
    capacity, overhead = 16 * GIB, 2 * GIB
    llm = []
    for label, weight_bytes, context in [
        ("BF16", params * 2, 8192),
        ("ideal_4bit", params // 2, 8192),
        ("ideal_4bit", params // 2, 32768),
    ]:
        kv_per_sequence = kv_per_token * context
        llm.append({
            "weight_format": label,
            "weight_bytes": weight_bytes,
            "weight_GiB": weight_bytes / GIB,
            "context_tokens": context,
            "KV_bytes_per_sequence": kv_per_sequence,
            "equal_traffic_batch": weight_bytes / kv_per_sequence,
            "ideal_capacity_batch": max(0, (capacity - overhead - weight_bytes) // kv_per_sequence),
        })

    compute, bandwidth = 100e12, 500e9
    ridge = compute / bandwidth
    k = n = 4096
    element_bytes = 2
    denominator = 2 * k * n - ridge * element_bytes * (k + n)
    assert denominator > 0
    exact_rows = ridge * element_bytes * k * n / denominator
    # Check exact finite-size model against its predicted equality.
    intensity = 2 * exact_rows * k * n / (element_bytes * (exact_rows*k + k*n + exact_rows*n))
    assert math.isclose(intensity, ridge, rel_tol=1e-12)

    moe = [{"batch": b, "expected_active_experts": 64*(1-(1-2/64)**b),
            "mean_tokens_per_expert": b*2/64} for b in [1, 8, 32, 64]]
    outstanding = 100e9 * 100e-9 / 64
    transfers = [{"bandwidth_GB_per_s": b, "payload_bytes": GIB,
                  "payload_time_ms": GIB/(b*1e9)*1000} for b in [25, 200]]
    diffusion = [{"steps": steps, "latency_ms": 80+steps*20,
                  "fixed_fraction": 80/(80+steps*20)} for steps in [40, 4, 1]]
    prompt, generated = 8192, 1024
    kv_reads = kv_per_token*(generated*prompt+generated*(generated-1)//2)
    # Independent loop checks the arithmetic-series expression.
    assert kv_reads == sum(kv_per_token*(prompt+t) for t in range(generated))
    assert llm[0]["ideal_capacity_batch"] == 0
    assert llm[1]["ideal_capacity_batch"] == 10
    assert llm[2]["ideal_capacity_batch"] == 2
    assert kv_per_token == 128*1024

    return {
        "status": "analytical_illustrations_not_measurements",
        "units": {"GB": "10^9 bytes", "GiB": "2^30 bytes", "TFLOP": "10^12 FLOP"},
        "assumptions": [
            "All hardware rates are hypothetical sustained rates, not product specifications.",
            "LLM weights stream once per step; ordinary full-context KV is read once.",
            "Quantization metadata, fragmentation, extra workspace and traffic are omitted.",
            "Compute ceiling is held fixed between illustrative weight formats.",
            "MoE tokens independently choose k distinct experts uniformly from E.",
            "Transfer examples omit startup latency and shared-resource contention.",
        ],
        "llm_inputs": {"parameters": params, "layers": layers, "KV_heads": kv_heads,
                       "head_dimension": head_dim, "KV_element_bytes": kv_bytes,
                       "usable_memory_bytes": capacity, "other_runtime_bytes": overhead},
        "KV_bytes_per_cached_token_per_sequence": kv_per_token,
        "llm_capacity_and_traffic": llm,
        "projection_ridge": {"compute_FLOP_per_s": compute, "bandwidth_bytes_per_s": bandwidth,
                             "ridge_FLOP_per_byte": ridge,
                             "BF16_weight_dominated_rows": ridge*2/2,
                             "ideal_4bit_weight_dominated_rows": ridge*0.5/2,
                             "BF16_k": k, "BF16_n": n,
                             "BF16_exact_ideal_GEMM_rows": exact_rows},
        "memory_parallelism": {"bandwidth_bytes_per_s": 100e9, "latency_s": 100e-9,
                               "request_bytes": 64, "required_outstanding_continuous": outstanding,
                               "required_outstanding_rounded_up": math.ceil(outstanding)},
        "moe_occupancy": {"experts": 64, "top_k": 2, "points": moe},
        "transfer_lower_bounds": transfers,
        "decode_KV_growth": {"prompt_tokens": prompt, "generated_tokens": generated,
                             "total_KV_read_bytes": kv_reads,
                             "initial_step_KV_bytes": kv_per_token*prompt,
                             "last_step_KV_bytes": kv_per_token*(prompt+generated-1)},
        "diffusion_fixed_cost": {"fixed_ms": 80, "denoiser_ms_per_step": 20,
                                 "equal_cost_steps": 4, "points": diffusion,
                                 "forty_to_one_step_speedup": 880/100},
        "pipeline_ideal_efficiency": [{"stages": 4, "microbatches": m,
                                       "efficiency": m/(m+4-1)} for m in [1, 4, 16, 64]],
        "compilation_amortization": {"extra_startup_s": 30, "saving_s_per_call": 0.01,
                                     "equal_cost_calls": 3000,
                                     "first_integer_call_count_with_net_gain": 3001},
        "illustrative_MM1": {"warning": "Not a calibrated model of LLM serving",
                             "service_rate_per_s": 100,
                             "points": [{"arrival_rate_per_s": a, "mean_system_time_s": 1/(100-a)}
                                        for a in [50, 80, 90, 95, 99]]},
    }


def validate():
    failures = []
    docs = sorted(ROOT.glob("*.md"))
    for path in docs:
        content = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", content):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            resolved = path.parent / unquote(target.split("#", 1)[0])
            if not resolved.exists():
                failures.append(f"Missing local target in {path.name}: {target}")
    atlas = (ROOT / "transition-atlas.md").read_text(encoding="utf-8")
    ids = re.findall(r"^### (BT-\d{2})", atlas, re.M)
    assert ids == [f"BT-{i:02d}" for i in range(1, 33)], ids
    ledger = (ROOT / "evidence-ledger.md").read_text(encoding="utf-8")
    sources = re.findall(r"^### (S\d{2})", ledger, re.M)
    assert sources == [f"S{i:02d}" for i in range(1, 41)], sources
    record = json.loads((ROOT / "transition-record-template.json").read_text(encoding="utf-8"))
    assert record["status"] == "template_not_measured"
    assert record["observation"]["boundary_interval"] is None
    if failures:
        raise AssertionError("\n".join(failures))
    return {"markdown_files": len(docs), "transition_protocols": len(ids),
            "evidence_entries": len(sources),
            "word_counts": {p.name: len(p.read_text(encoding="utf-8").split()) for p in docs},
            "local_link_validation": "passed",
            "external_links": "not checked by this offline script"}


if __name__ == "__main__":
    output = examples()
    (ROOT / "analytical-examples.json").write_text(json.dumps(output, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(validate(), indent=2))
    print("MoE expected active experts:", [(p["batch"], round(p["expected_active_experts"], 2))
                                          for p in output["moe_occupancy"]["points"]])
