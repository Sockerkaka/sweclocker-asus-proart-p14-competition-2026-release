# Coding conventions contract

This is the shared maintenance agreement for the hardware discovery and future benchmark
project. Apply it to notebook cells, application modules, tests, and examples. Prefer
small, explainable changes. Record deliberate exceptions near the code and update this
document when an agreed convention changes.

## 1. Priorities

1. Write idiomatic Python following PEP 8 and the project's automated formatter.
2. Make behavior readable, correct, and safe, especially at external-data boundaries.
3. Use established Python packaging, testing, and maintenance practices proportional
   to the project's size.
4. Use strict static typing and explicit validation. Prefer look-before-you-leap
   checks when they clarify types and required values.
5. Respect the author's familiarity with C# and Java: explicit contracts, useful
   intermediate variables, and clear responsibilities are welcome. Translate those
   ideas into Python instead of copying language-specific ceremony.
6. Use sound object-oriented design when objects are useful; do not force stateless
   functions into classes merely to make the project look object-oriented.
7. Keep knowledge visible in names, types, units, documentation, and helpful errors.
8. Improve maintainability through focused reviews and tests rather than adding
   abstractions, configuration, or defensive code without a concrete purpose.

Correctness and necessary safety checks take precedence over stylistic brevity.
PEP 8 permits project conventions; this project uses Ruff's 100-character formatting
width rather than treating the traditional 79-character guideline as an absolute rule.

## 2. Naming and formatting

- Use four spaces, snake_case functions/variables, PascalCase classes/TypedDicts,
  and UPPER_CASE constants. Use UTF-8 and let Ruff format Python and notebook code.
- Use descriptive names: `total_bytes`, `logical_processor_count`, `raw_name`.
  Include units in numeric field names where useful.
- Prefer straightforward loops and guard clauses to dense expressions or nested
  comprehensions. A short, obvious comprehension is fine.
- Use explicit intermediate values when they explain a transformation. Avoid both
  clever one-liners and unnecessary temporary variables that add no meaning.
- Prefer named arguments when adjacent values could be confused. Do not add Java-style
  getters/setters or redundant wrapper classes around plain data.
- Keep functions focused on one responsibility. Split files by coherent purpose,
  not a mandatory line count. Review growth when a file becomes difficult to navigate.

## 3. Type contracts

- Annotate every function parameter and return value, including `-> None` in tests.
  Conventional `self`/`cls` parameters do not need redundant annotations.
- Use `TypedDict` for structured dictionary records and `Literal` for closed categories.
  Use discriminated unions when different categories have different attributes.
- Use `object` for unvalidated external values. Validate and narrow before use.
  Do not pretend `json.loads()` has already produced a valid application record.
- Avoid explicit `Any`. Library boundaries that expose Any should immediately store
  the result as `object` and validate it. Do not propagate Any through the application.
- Annotate local containers, optional values, and intermediate values when the type
  clarifies intent. Accurate inference for obvious values and loop variables is fine.
- Use `str | None` when unknown is a valid state. Optional is a precise contract,
  not weaker typing. Never use zero or an empty string to disguise missing data.
- Use `Mapping`/`Sequence` for read-only input contracts where appropriate, and concrete
  list/dict types for owned, mutable results.
- Use casts only to bridge a documented static-checker limitation after runtime checks.
  A cast does not validate or convert a value. Avoid blanket ignores and `noqa` directives.
- Run Pyright in strict mode. Ruff is the linter/formatter, not a replacement for
  a static type checker. Keep IntelliSense consistent with these project settings.
- Current implementation requires Python 3.12+ (`type` aliases). Validate on additional
  versions before claiming broad compatibility; development currently runs on 3.14.

## 4. Runtime validation and exceptions

- Validate at trust boundaries: OS command output, decoded JSON, imported reports,
  and other external data. Internal typed code can rely on established contracts.
- Check absence (`is None`), type (`isinstance`), and allowed value/range separately.
  Truthiness is not a type check. Zero, False, empty text, None, and NaN are different.
- For required text: None is missing, a non-string is a type error, and blank/whitespace
  text is an invalid value. Strip surrounding whitespace where normalization is intended.
- Fallback fields are used only when the primary field is absent/None. Do not silently
  hide an incorrectly typed or blank primary field unless the field contract says so.
- Counts are nonnegative integers or None. Reject bool even though bool subclasses int.
  Reject floats, including NaN/infinity, in integer fields. When float measurements are
  introduced, explicitly check finiteness and their domain-specific range.
- Use TypeError for inappropriate types and ValueError for unacceptable values.
  `FieldTypeError(TypeError)` and `FieldValueError(ValueError)` identify expected
  data-validation failures that collectors can report. Do not add one class per field.
- Catch only failures the current layer can explain or recover from. Collectors catch
  recognized field-validation and OS/command errors; unrelated programming errors surface.
- Preserve original causes with `raise ... from error` when translating exceptions.
  Include the relevant field or operation in messages; avoid unnecessary sensitive data.
- LBYL is useful for stable in-memory data. For filesystem/process operations, perform
  the operation and handle its specific failure: checking existence first cannot prevent
  a race or guarantee that a command will succeed.
- Do not use `assert` for production validation; assertions can be disabled. Assertions
  are appropriate for tests.

## 5. Architecture and OOP

- Separate parsing, OS commands, collection policy, and report assembly.
- Keep parsers deterministic and independent of the host. Pass sample data directly.
- Use functions for stateless transformations. Introduce a class when it owns meaningful
  state/invariants or provides a useful interchangeable implementation.
- Prefer composition over inheritance. Use Protocol or an abstract interface when
  multiple real backends require it, not for hypothetical future complexity.
- Keep schema definitions and validation rules authoritative in one place. Do not
  maintain parallel handwritten notebook and Python-module implementations.
- Preserve hardware identity separately from runtime capabilities and measured performance.
  Discovery cannot establish INT4/INT8 throughput or FLOPS.

## 6. Package, notebook, and testing workflow

- The installable `src/hardware_benchmark/` package is authoritative. Discovery,
  benchmarks, reporting, storage, and the CLI have separate responsibilities.
- Notebooks are learning diaries and experiment clients. Import the package; do not
  copy production implementations into cells. Restart the kernel after package edits.
- Install with `python -m pip install -e ".[dev]"`. Use the same environment for the
  notebook kernel, test runner, and static checker. Tests use ordinary package imports.
- Keep tests under `tests/unit/` and `tests/integration/`, named `test_*.py`, with
  descriptive `test_*` functions. Use pytest, pytest.raises, and parameterization.
- Keep fixtures local unless shared; put shared fixtures in conftest.py, reusable test
  helpers in tests/support/, and larger OS responses in tests/data/.
- Mock hardware/process boundaries. Default tests must not require elevated rights,
  foreign OS tools, or accelerator hardware. Tiny CPU correctness runs are acceptable;
  do not assert performance thresholds in correctness tests.
- Test meaningful behavior: malformed data, fallback rules, allocation budgets,
  result validation, mutation isolation, partial discovery failure, and JSON persistence.
- Test intentionally malformed arguments at object boundaries where possible. A narrow,
  explained type-checker suppression is acceptable when deliberately violating a typed API.
- Type internal application records precisely. Frozen dataclasses are appropriate for
  configuration/results; use tuples for immutable sample collections. TypedDict describes
  serialized reports. Conversion to JSON must be explicit and avoid propagating Any.
- Version result schemas and workload semantics independently. Record backend, actual
  device, dtype, dimensions, seed/generator, versions, timing samples, and hardware snapshot.
- State the timed region and memory-budget meaning. Separate input generation and
  correctness validation from workload timing. Reject non-finite timings/results and
  use allow_nan=False when exporting. A workload baseline is not a universal CPU score.
- Keep new result files separate. Storage refuses to overwrite existing files; output
  paths are explicit and do not depend on the installed package's source location.
- Add backend abstractions and shared utilities only when real additional workloads
  need them. The predictor can later consume reports without joining the benchmark runtime.

## 7. Documentation and review

- Put knowledge in the world: explain each notebook section's inputs, outputs, units,
  unknown-value rules, and purpose. Document why a choice exists, not each obvious line.
- Use docstrings for public behavior and non-obvious helpers. Explain exceptions and
  side effects where relevant. Keep examples small enough for a beginner to trace.
- Update tests and explanatory Markdown together when a contract changes. Never change
  expected exceptions solely to make a failing test green without deciding the contract.
- Review for broad exception catches, hidden mutation, duplicated rules, ambiguous names,
  stale comments, unsupported claims, and needless abstractions.
- Complete each task with its focused behavioral tests and strict Pyright/Ruff checks
  for Python changes. At milestone completion run full pytest, Pyright, Ruff lint/format,
  and the appropriate bounded CLI demonstration. Documentation-only changes need link,
  status and consistency checks rather than unrelated runtime tests. Notebook smoke
  checks apply when notebook examples change; notebooks are not routine build gates.
  State which OSes were simulated versus tested live and link evidence to the revision.
- Ask about consequential ambiguous behavior. Resolve routine implementation choices
  using these conventions and explain meaningful decisions in the change summary.

## Reference points

- [PEP 8](https://peps.python.org/pep-0008/)
- [Python typing](https://docs.python.org/3/library/typing.html)
- [pytest project layout guidance](https://docs.pytest.org/en/stable/explanation/goodpractices.html)
- [Ruff type-check exception rule](https://docs.astral.sh/ruff/rules/type-check-without-type-error/)

## 8. Experiment semantics and documentation invariants

Use the [canonical vocabulary](../src/hardware_benchmark/main_design.md#experiment-vocabulary-and-ownership-contract)
and [suite protocols](../src/hardware_benchmark/experiments/suites_design.md). Trial maps to
attempt in future lifecycle records; it does not rename legacy run IDs or timing samples.
Keep dataset recipe, model/workload recipe, challenge requests, participant observations,
case identity, and trial identity distinguishable. Do not introduce a universal configuration
dictionary or rename public interfaces solely to match conceptual nouns.

For each experiment change, document the question, varied axes, held-fixed conditions,
uncontrolled confounders, stage timing, work/stopping rule, budgets and enforcement limits,
correctness/quality criteria, and allowed conclusions. Version semantic changes; retain
requested and effective values. Source datatypes, prepared storage types, compute precision,
and accumulation precision are different facts. Estimated memory is not a measured limit.

Generate/prepare outside compute-only timing; explicitly declared preparation or lifecycle
workloads may time those stages. This does not change CPU workload 1.0. Independent training
trials reset model/optimizer/random state according to their recipe. Record continuation,
warmup mutation, cache policy, and shared resources when applicable; do not disguise them.

Never replace timeout/OOM/skipped/unsupported with numeric zero, infer a global maximum
from sparse tested sizes, or assert a desired trend as correctness acceptance. Preserve
partial evidence and exclusion reasons. Correctness tests should verify these semantics,
not assert that rectangular/sparse/parallel work must be faster or slower.

Each requirement has one owning contract. Cross-cutting changes update owner, consumers,
task gates and evidence together, without duplicating a second independent specification.
Mark documented intent, implementation target, source-observed behavior, automated checks,
and native measurements separately. Preserve historical records and unrelated changes.
Detail necessary for reproducibility takes priority over shortening a contract. Ask only
about consequential unresolved choices; record routine choices and open activation inputs.
