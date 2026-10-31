"""Build research metadata and analytical examples. No benchmarks or network calls.

Uses Python standard library only. Run from any working directory.
All generated files stay beside this script. Dataset profiles remain unmeasured.
"""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def metrics(*entries):
    return [{"name": name, "unit": unit, "definition": definition}
            for name, unit, definition in entries]


TAXONOMY = [
    {"id": "DP-01", "name": "Sparsity", "core": True,
     "stage": ["logical_data", "representation"],
     "metrics": metrics(
         ("logical_nnz", "entries", "Mathematically nonzero entries after declared duplicate/zero handling"),
         ("stored_entries", "entries", "Entries physically represented, including explicit zeros if retained"),
         ("density", "fraction", "Logical nnz divided by logical rows times columns"),
         ("row_nnz_quantiles", "entries_per_row", "Quantiles with probabilities and quantile convention declared"),
         ("row_max_mean_ratio", "ratio", "Maximum row occupancy divided by mean; undefined when mean is zero"),
         ("block_occupancy", "fraction", "Occupied entries or blocks under a declared block shape and denominator"),
         ("index_width", "bytes", "Physical index width; record row pointers separately")),
     "matched_invariants": ["dimensions", "nnz", "value multiset where possible", "dense feature width"],
     "mechanisms": ["load imbalance", "gather locality", "metadata traffic", "format padding", "kernel eligibility"],
     "confounders": ["explicit zeros", "duplicate indices", "conversion", "format", "precision"],
     "source_ids": ["S05", "S06", "S07"], "transition_ids": ["BT-02", "BT-03", "BT-04", "BT-05", "BT-24", "BT-32"]},
    {"id": "DP-02", "name": "Frequency skew", "core": True,
     "stage": ["logical_data", "access_trace"],
     "metrics": metrics(
         ("top_k_mass", "fraction", "Access mass covered by k most frequent keys; store k and window"),
         ("hot_set_size", "keys", "Smallest key set covering a declared access-mass target"),
         ("concentration", "probability", "Sum of squared empirical key probabilities"),
         ("entropy", "bits", "Minus sum p log2 p; state estimator and support"),
         ("frequency_drift", "declared_distance", "Distribution distance across specified time windows")),
     "matched_invariants": ["request count", "key universe", "table allocation", "pooling length"],
     "mechanisms": ["cache reuse", "contention", "shard imbalance"],
     "confounders": ["temporal order", "finite-sample support", "updates versus reads", "placement"],
     "source_ids": ["S08", "S09"], "transition_ids": ["BT-03", "BT-04", "BT-13", "BT-27"]},
    {"id": "DP-03", "name": "Cardinality", "core": True,
     "stage": ["logical_data", "representation", "access_trace"],
     "metrics": metrics(
         ("observed_distinct", "keys", "Distinct values observed in the declared subset/window"),
         ("allocated_capacity", "rows_or_buckets", "Physical representation capacity, distinct from observed support"),
         ("batch_unique", "keys_per_batch", "Distribution of unique keys accessed per batch"),
         ("occupied_hash_buckets", "buckets", "Observed occupied buckets under a specified hash mapping"),
         ("coverage", "fraction", "Fraction of samples where a feature is present"),
         ("pooling_length", "lookups_per_present_feature", "Distribution conditional on feature presence")),
     "matched_invariants": ["records", "schema", "lookup count"],
     "mechanisms": ["working-set capacity", "duplicate accesses", "dictionary fallback", "hash collisions"],
     "confounders": ["skew", "subsampling", "hash allocation", "label relationships"],
     "source_ids": ["S08", "S10", "S22"], "transition_ids": ["BT-03", "BT-16", "BT-24", "BT-27"]},
    {"id": "DP-04", "name": "Sequence length distribution", "core": True,
     "stage": ["representation", "execution_policy"],
     "metrics": metrics(
         ("useful_tokens", "tokens", "Tokens retained after declared template/tokenization/truncation"),
         ("supervised_tokens", "tokens", "Tokens contributing to the loss under the declared masking"),
         ("length_quantiles", "tokens_per_sequence", "Quantiles with tokenizer, probabilities and convention"),
         ("sum_squared_lengths", "token_pairs", "Sum of squared sequence lengths, a full-attention work proxy"),
         ("padded_slots", "token_slots", "Sum of actually padded batch slots, not useful tokens"),
         ("batch_maxima", "tokens", "Distribution of longest sequence per batch"),
         ("input_output_length_joint", "declared_joint_summary", "Joint prompt/output lengths with stopping policy")),
     "matched_invariants": ["sequence count", "useful-token budget", "exact multiset for regrouping"],
     "mechanisms": ["padding", "attention interactions", "KV residency", "stragglers", "update count"],
     "confounders": ["tokenizer", "packing boundaries", "loss weighting", "generation policy", "batching"],
     "source_ids": ["S01", "S02", "S03", "S04"], "transition_ids": ["BT-06", "BT-07", "BT-08", "BT-09", "BT-14", "BT-15", "BT-18"]},
    {"id": "DP-05", "name": "Graph degree and topology", "core": True,
     "stage": ["logical_data", "representation", "execution_policy"],
     "metrics": metrics(
         ("degree_quantiles", "neighbors", "Separate in/out degree; state loops and duplicate policy"),
         ("degree_variance", "neighbors_squared", "Population or sample variance explicitly specified"),
         ("clustering", "fraction", "Specified local/global clustering estimator"),
         ("partition_cut_fraction", "fraction", "Edges crossing a specified partition divided by declared edge count"),
         ("sampled_unique_nodes", "nodes", "Unique nodes materialized by the actual sampler"),
         ("neighbor_overlap", "declared_ratio", "Deduplication/overlap with numerator, denominator and hop defined"),
         ("edge_span", "node_id_distance", "ID-dependent locality proxy, not an invariant graph statistic")),
     "matched_invariants": ["N and E", "degree sequence for rewiring", "exact graph for relabeling"],
     "mechanisms": ["sampling expansion", "load imbalance", "reuse", "communication"],
     "confounders": ["feature width", "directed conversion", "sampler", "IDs", "task semantics"],
     "source_ids": ["S11", "S12", "S21"], "transition_ids": ["BT-03", "BT-04", "BT-22", "BT-26", "BT-31"]},
    {"id": "DP-06", "name": "Image volume and video geometry", "core": True,
     "stage": ["logical_data", "preprocessing", "representation", "execution_policy"],
     "metrics": metrics(
         ("source_shapes", "pixels_or_voxels_per_axis", "Shape distribution before model preprocessing"),
         ("final_shapes", "pixels_or_voxels_per_axis", "Shapes after crop/resize and before batching"),
         ("aspect_ratios", "ratio", "Declared axis ratio with orientation retained"),
         ("useful_pixels", "pixels", "Total useful spatial elements, channels recorded separately"),
         ("padded_pixels", "pixel_slots", "Actual rectangular or other padded execution slots"),
         ("patch_counts", "tokens", "Patch tokens after actual boundary and dropping policy"),
         ("frame_counts", "frames", "Frames retained by the temporal sampling policy")),
     "matched_invariants": ["record count", "pixel budget", "final shape for preprocessing isolation"],
     "mechanisms": ["decode work", "padding", "kernel shape", "workspace", "attention interactions"],
     "confounders": ["resize quality", "crop", "patch size", "codec", "token dropping"],
     "source_ids": ["S13", "S14", "S15", "S23"], "transition_ids": ["BT-05", "BT-22", "BT-28", "BT-29"]},
    {"id": "DP-07", "name": "Compressibility", "core": True,
     "stage": ["representation", "preprocessing"],
     "metrics": metrics(
         ("compression_ratio", "ratio", "Canonical decoded bytes divided by encoded bytes including declared metadata"),
         ("codec_configuration", "configuration", "Codec/version/level/block/window/dictionary and lossless status"),
         ("decode_throughput", "decoded_bytes_per_second", "Measured with hardware, concurrency and timing boundary"),
         ("encode_throughput", "decoded_bytes_per_second", "Measured compression input rate with setup included or excluded explicitly"),
         ("block_ratio_distribution", "ratio", "Compression ratios per declared independent block")),
     "matched_invariants": ["canonical decoded payload", "order", "shape and dtype for redundancy controls"],
     "mechanisms": ["transfer bytes", "decode compute", "cache capacity", "resource contention"],
     "confounders": ["lossy changes", "block policy", "caching", "codec placement", "encoding amortization"],
     "source_ids": ["S10", "S14", "S15", "S16"], "transition_ids": ["BT-16", "BT-17", "BT-22", "BT-23"]},
    {"id": "DP-08", "name": "Ordering and locality", "core": False,
     "stage": ["access_trace", "execution_policy"],
     "metrics": metrics(
         ("reuse_distance", "distinct_keys", "Distinct keys since last occurrence; first access is separate"),
         ("interarrival_gap", "requests_or_seconds", "Gap between occurrences with unit declared"),
         ("run_lengths", "requests", "Consecutive identical or grouped keys under a specified rule"),
         ("order_provenance", "description", "Chronological, shuffled, grouped, partitioned or transformed order")),
     "matched_invariants": ["exact record/request multiset"],
     "mechanisms": ["cache reuse", "batch padding", "storage reads", "compression"],
     "confounders": ["training trajectory", "online feasibility", "trace truncation", "cache initial state"],
     "source_ids": ["S05", "S09", "S11", "S14"], "transition_ids": ["BT-03", "BT-22", "BT-27", "BT-31"]},
    {"id": "DP-09", "name": "Dimensionality and layout", "core": False,
     "stage": ["representation"],
     "metrics": metrics(
         ("feature_width", "elements", "Dense feature or embedding width at the consuming operator"),
         ("strides", "bytes_or_elements", "Actual tensor strides with unit explicit"),
         ("dtype", "type", "Stored and compute types separately"),
         ("conversion_frequency", "conversions_per_job", "When materialization or format conversion occurs")),
     "matched_invariants": ["logical values", "shape", "precision"],
     "mechanisms": ["vectorization", "coalescing", "materialization", "kernel choice"],
     "confounders": ["hidden copies", "alignment", "unsupported operators"],
     "source_ids": ["S05", "S06"], "transition_ids": ["BT-02", "BT-05", "BT-32"]},
    {"id": "DP-10", "name": "Numerical and statistical difficulty", "core": False,
     "stage": ["logical_data", "learning_or_solver"],
     "metrics": metrics(
         ("conditioning", "condition_number", "Matrix/norm/estimator and regularization specified"),
         ("stopping_tolerance", "declared_error_unit", "Residual, prediction or quality stopping rule"),
         ("label_distribution", "counts_or_probabilities", "Class counts and missing-label treatment"),
         ("work_to_quality", "updates_tokens_or_iterations", "Work until the common quality target is reached")),
     "matched_invariants": ["dimensions", "tolerance or target quality", "algorithm family"],
     "mechanisms": ["iteration count", "convergence", "learned structure"],
     "confounders": ["hyperparameter tuning", "preconditioning", "seeds", "changed task"],
     "source_ids": ["S19"], "transition_ids": ["BT-21", "BT-25"]},
    {"id": "DP-11", "name": "Model-conditioned routing", "core": False,
     "stage": ["model_conditioned_trace"],
     "metrics": metrics(
         ("expert_load_distribution", "tokens_per_expert", "Per layer/step/rank, including shared experts separately"),
         ("distinct_experts", "experts", "Union activated over a declared token window"),
         ("routing_consistency", "declared_ratio", "Repeat/overlap statistic with exact window and definition"),
         ("remote_routing_fraction", "fraction", "Token-expert assignments crossing the declared device/node boundary")),
     "matched_invariants": ["checkpoint", "length distribution", "tokenizer", "decoding policy", "placement"],
     "mechanisms": ["expert reuse", "load imbalance", "communication", "offload"],
     "confounders": ["domain composition", "routing implementation", "generated lengths", "capacity policy"],
     "source_ids": ["S17", "S18"], "transition_ids": ["BT-12", "BT-13", "BT-27"]},
]


def write_json(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def analytical_examples():
    def seq(lengths):
        return {"lengths": lengths, "sequences": len(lengths), "useful_tokens": sum(lengths),
                "full_attention_pairs": sum(x*x for x in lengths),
                "causal_attention_pairs": sum(x*(x+1)//2 for x in lengths),
                "padded_token_slots": len(lengths)*max(lengths)}
    uniform, varied = seq([256]*4), seq([128, 128, 128, 640])
    assert uniform["useful_tokens"] == varied["useful_tokens"] == 1024
    assert varied["full_attention_pairs"]/uniform["full_attention_pairs"] == 1.75
    square, mixed = [(256,256)]*2, [(128,512),(512,128)]
    def image_shape(shapes):
        return {"shapes_HW": shapes, "useful_pixels": sum(h*w for h,w in shapes),
                "padded_pixel_slots": len(shapes)*max(h for h,w in shapes)*max(w for h,w in shapes)}
    geom = [image_shape(square), image_shape(mixed)]
    assert geom[0]["useful_pixels"] == geom[1]["useful_pixels"] == 131072
    assert geom[1]["padded_pixel_slots"] / geom[0]["padded_pixel_slots"] == 4
    graph_edges = [ [(i,(i+1)%6) for i in range(6)], [(0,i) for i in range(1,6)]+[(1,2)] ]
    graphs = []
    for edges in graph_edges:
        degree = [0]*6
        assert len(set(tuple(sorted(e)) for e in edges)) == len(edges) == 6
        for u,v in edges:
            assert u != v
            degree[u] += 1
            degree[v] += 1
        graphs.append({"nodes": 6, "edges": edges, "degrees": degree,
                       "fanout_cap": 2, "selected_seed_neighbor_incidences": sum(min(x,2) for x in degree)})
    assert [x["selected_seed_neighbor_incidences"] for x in graphs] == [12,9]
    U, R, D = 2**30, 4, 2e9
    compression = [{"decoded_bytes": U, "ratio": R, "decode_bytes_per_s": D,
                    "link_bytes_per_s": B, "raw_s": U/B,
                    "compressed_serial_s": U/(R*B)+U/D,
                    "required_decode_rate_for_benefit": R*B/(R-1)} for B in [1e9,10e9]]
    assert compression[0]["compressed_serial_s"] < compression[0]["raw_s"]
    assert compression[1]["compressed_serial_s"] > compression[1]["raw_s"]
    sparse = [{"row_nnz": rows, "dimensions": [4,8], "nnz": sum(rows),
               "CSR_bytes_FP32_int32": sum(rows)*8+5*4,
               "simple_ELLPACK_entry_slots": 4*max(rows)} for rows in [[2,2,2,2],[1,1,1,5]]]
    assert [x["CSR_bytes_FP32_int32"] for x in sparse] == [84,84]
    return {"status": "analytical_examples_not_hardware_measurements",
            "assumptions": ["Independent attention sequences; full or ideal causal interaction counts",
                            "Rectangular image padding to per-batch maximum height and width",
                            "Simple undirected graphs; each node a seed; up to two distinct neighbors",
                            "Compression uses hypothetical rates and serial transfer plus decode",
                            "Static cache of top-frequency equal-size keys; no cold-start overhead",
                            "Simple CSR/ELLPACK storage accounting, not a library allocation measurement"],
            "sequence_lengths": [uniform,varied], "image_geometry": geom, "graph_sampling": graphs,
            "compression": compression, "sparse_storage": sparse,
            "static_cache": {"keys": 1000, "cached_keys": 100,
                             "uniform_hit_probability": 0.1, "concentrated_hit_probability": 0.9,
                             "miss_ratio_uniform_to_concentrated": 9},
            "uniform_expected_unique": [{"cardinality": c, "draws": 1000,
                                          "expected_unique": c*(-math.expm1(1000*math.log1p(-1/c)))}
                                         for c in [100,1000,10000]]}


def schema():
    property_ids = [p["id"] for p in TAXONOMY]
    measurement = {"type": "object", "additionalProperties": False,
                   "required": ["status", "value", "unit", "method", "stage"],
                   "properties": {
                       "status": {"enum": ["unknown", "exact", "sampled", "estimated", "source_reported", "analytical"]},
                       "value": {"type": ["number", "string", "array", "object", "boolean", "null"]},
                       "unit": {"type": "string"}, "method": {"type": ["string", "null"]},
                       "stage": {"type": "string"}, "uncertainty": {}, "source_ids": {"type": "array", "items": {"type": "string"}}},
                   "allOf": [{"if": {"properties": {"status": {"const": "unknown"}}},
                              "then": {"properties": {"value": {"type": "null"}}}}]}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "Dataset property profile",
            "type": "object", "additionalProperties": False,
            "required": ["profile_id", "status", "dataset", "size_vector", "properties", "execution_context", "provenance"],
            "properties": {
                "profile_id": {"type": ["string", "null"]},
                "status": {"enum": ["template_not_measured", "measured", "source_reported", "analytical_example"]},
                "dataset": {"type": "object", "required": ["name", "revision", "subset", "transformations"],
                            "properties": {"name": {"type": ["string", "null"]}, "revision": {"type": ["string", "null"]},
                                           "subset": {}, "transformations": {"type": "array"}}},
                "size_vector": {"type": "object", "additionalProperties": {"$ref": "#/$defs/measurement"}},
                "properties": {"type": "object", "propertyNames": {"enum": property_ids},
                               "additionalProperties": {"type": "object", "additionalProperties": {"$ref": "#/$defs/measurement"}}},
                "execution_context": {"type": "object"}, "provenance": {"type": "object"}},
            "$defs": {"measurement": measurement}}


def main():
    ledger = (ROOT/"evidence-ledger.md").read_text(encoding="utf-8")
    source_records = []
    for match in re.finditer(r"^## (S\d{2}) — ([^\n]+)\n(.*?)(?=^## |\Z)", ledger, re.M|re.S):
        sid,title,body = match.groups()
        source_records.append({"id": sid, "title": title, "urls": re.findall(r"\]\((https://[^)]+)\)", body)})
    assert [s["id"] for s in source_records] == [f"S{i:02d}" for i in range(1,26)]
    source_ids = {s["id"] for s in source_records}
    property_ids = {p["id"] for p in TAXONOMY}
    assert len(property_ids) == 11 and sum(p["core"] for p in TAXONOMY) == 7
    old_atlas = (ROOT.parent/"bottleneck-transitions-2026-10-23/transition-atlas.md").read_text(encoding="utf-8")
    transition_ids = set(re.findall(r"^### (BT-\d{2})",old_atlas,re.M))
    for prop in TAXONOMY:
        assert set(prop["source_ids"]) <= source_ids
        assert set(prop["transition_ids"]) <= transition_ids
        assert len({m["name"] for m in prop["metrics"]}) == len(prop["metrics"])
    experiment_text = (ROOT/"experiments.md").read_text(encoding="utf-8")
    experiments = []
    for match in re.finditer(r"^### (PX-\d{2}) ([^\n]+)\n(.*?)(?=^### |^## |\Z)", experiment_text, re.M|re.S):
        eid,title,body = match.groups()
        pids = re.findall(r"DP-\d{2}", body)
        sids = re.findall(r"S\d{2}", body)
        tids = re.findall(r"BT-\d{2}", body)
        assert set(pids) <= property_ids and set(sids) <= source_ids and set(tids) <= transition_ids
        experiments.append({"id": eid, "title": title, "status": "proposed_not_run",
                            "property_ids": pids, "source_ids": sids, "transition_ids": tids,
                            "protocol": body.strip()})
    assert [e["id"] for e in experiments] == [f"PX-{i:02d}" for i in range(1,21)]
    write_json("property-taxonomy.json", {"schema_version": "0.1", "status": "research_ontology",
                                         "research_cutoff": "2026-10-24", "properties": TAXONOMY})
    write_json("experiment-index.json", {"status": "proposed_not_run", "experiments": experiments})
    write_json("source-index.json", {"research_cutoff": "2026-10-24", "sources": source_records})
    write_json("analytical-examples.json", analytical_examples())
    write_json("dataset-profile.schema.json", schema())
    template = {"profile_id": None, "status": "template_not_measured",
                "dataset": {"name": None, "revision": None, "subset": None, "transformations": []},
                "size_vector": {}, "properties": {}, "execution_context": {},
                "provenance": {"measurement_date": None, "sampling_design": None, "artifacts": []}}
    for prop in TAXONOMY:
        template["properties"][prop["id"]] = {m["name"]: {"status": "unknown", "value": None,
            "unit": m["unit"], "method": None, "stage": prop["stage"][0]} for m in prop["metrics"]}
    for key,unit in [("records","records"),("useful_tokens","tokens"),("stored_entries","entries"),
                     ("nodes","nodes"),("logical_edges","edges"),("decoded_pixels","pixels"),
                     ("decoded_bytes","bytes"),("encoded_bytes","bytes")]:
        template["size_vector"][key] = {"status": "unknown", "value": None, "unit": unit,
                                        "method": None, "stage": "declare_at_measurement"}
    write_json("dataset-profile-template.json", template)
    sample = {"profile_id": "synthetic-lengths-uniform-4x256", "status": "analytical_example",
              "dataset": {"name": "Four declared sequence lengths", "revision": "1", "subset": "all four lengths",
                          "transformations": []}, "size_vector": {}, "properties": {"DP-04": {}},
              "execution_context": {"model": None, "tokenizer": "not applicable; lengths declared directly"},
              "provenance": {"method": "integer arithmetic", "hardware_benchmark": False,
                             "artifact": "analytical-examples.json"}}
    for key,value,unit in [("useful_tokens",1024,"tokens"),("sum_squared_lengths",262144,"token_pairs"),
                           ("padded_slots",1024,"token_slots")]:
        sample["properties"]["DP-04"][key] = {"status": "analytical", "value": value, "unit": unit,
                                               "method": "four lengths of 256; batch padded to maximum", "stage": "execution_policy"}
    write_json("example-profile.json", sample)
    # Structural checks are not claimed to be a full JSON Schema validator.
    required = set(schema()["required"])
    for profile in [template,sample]:
        assert required <= profile.keys()
        for group in profile["properties"].values():
            for m in group.values():
                assert set(schema()["$defs"]["measurement"]["required"]) <= m.keys()
                if m["status"] == "unknown":
                    assert m["value"] is None
    for path in ROOT.glob("*.json"):
        json.loads(path.read_text(encoding="utf-8"))
    docs = list(ROOT.glob("*.md"))
    for path in docs:
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if not target.startswith(("https://","http://","#")):
                assert (path.parent/target.split("#")[0]).exists(), (path.name,target)
    print(json.dumps({"property_families": len(TAXONOMY), "core_families": 7,
                      "metric_definitions": sum(len(p["metrics"]) for p in TAXONOMY),
                      "experiments": len(experiments), "sources": len(source_records),
                      "word_counts": {p.name: len(p.read_text(encoding="utf-8").split()) for p in docs},
                      "checks": "calculations, graph invariants, IDs, JSON parsing, profile structure, local links passed",
                      "not_checked": "external URL availability and full JSON Schema conformance"}, indent=2))


if __name__ == "__main__":
    main()
