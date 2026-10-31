# US2: Configure and compare benchmark runs

Status: Draft
Scope: Proposed advanced benchmark experience; release priority to be decided

## User story

As a power user,
I want to adjust supported benchmark settings and compare several runs,
so that I can understand how specific changes affect performance on my computer.

## User context

I am comfortable exploring technical settings, but I need to know what each
setting changes and which combinations the tool supports.

I want more detail than the beginner preset provides, while keeping enough
context to distinguish a meaningful comparison from unrelated results.

## Acceptance criteria

1. **Discoverable configuration**
   I can inspect supported settings, their defaults, and their meaning before
   starting. Unsupported settings or combinations receive a clear explanation.

2. **A reviewable, bounded plan**
   Before execution, I can review the selected workload, settings, and number
   of planned cases and trials. Requests outside supported limits are rejected
   with an explanation. Resource estimates are labeled as estimates.

3. **Explicit changes**
   I can compare supported configurations that differ in an identified setting,
   such as input size. The tool records requested and effective settings and
   does not silently shrink the workload or substitute a different execution target.

4. **Useful comparisons**
   Results show the settings that differ, measurement units, and relevant timing
   boundaries. Results that do not satisfy the comparison policy are separated
   or clearly marked rather than presented as an equivalent comparison.

5. **Access to detail**
   I can inspect individual measurements and applicable summary statistics,
   and reopen saved results without rerunning the benchmark. Repetition labels
   distinguish samples within a trial from separate trials.

6. **Visible incomplete work**
   Progress identifies the current case and overall completion. I can request
   a stop, retain completed results, and see which cases failed, were cancelled,
   were unsupported, or were not started.

## Possible interface choices

- An advanced settings panel alongside beginner presets.
- A preview table of planned cases and changed settings.
- Comparison charts with access to the underlying values.
- A way to reuse a saved configuration for a new run.

These are design options; the acceptance criteria define the outcome.

## Outside this story

- Arbitrary combinations of every workload, model, and hardware target.
- Automatic overclocking, driver installation, or power-plan changes.
- Unbounded parameter sweeps or automatic selection of the fastest device.
- A universal hardware score derived from unrelated benchmarks.

## Original human draft

The [original notes from main](original-drafts/main-private-revision-041/US2_power_user_benchmark_usage.md) are preserved verbatim alongside this expanded draft.
