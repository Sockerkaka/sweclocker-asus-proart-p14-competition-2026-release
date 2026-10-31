# Spring-cleaning execution record — 2026-10-30

Project Maintainer requested execution of the [spring-cleaning plan](spring_cleaning_plan_2026-10-30.md).
This records five completed evidence-preserving cleanup batches. It does not assert that
every old artifact or code path has been classified or that a release gate has passed.

## Removed regenerable extracted copies

Each deleted `HardwareBenchmark/` tree contained exactly the listed number of files; each
matched its retained ZIP's member names, file sizes and CRC32 values with no missing,
extra or mismatched files. Each ZIP passed its integrity test and its SHA-256 matched its
existing recorded checksum. Paths were checked inside the named project subtree and scanned
for links/junctions before removal. No archive was deleted. CRC comparison is not a
cryptographic proof that every extracted byte is identical.

| Deleted extracted copy | Files | Logical bytes | Retained ZIP | ZIP SHA-256 |
| --- | ---: | ---: | --- | --- |
| `dist/m4b-preview-v1/HardwareBenchmark/` | 1,308 | 173,105,563 | `dist/m4b-preview-v1/HardwareBenchmark-Windows-x64.zip` | `ce2ffd06be7e4c8375a9242f78cad5767af0376d9250930e9974247a29745e1e` |
| `dist/m4b-preview-v2/HardwareBenchmark/` | 1,308 | 173,106,164 | `dist/m4b-preview-v2/HardwareBenchmark-Windows-x64.zip` | `2885f63d77c82d30cf1ca3ae7ec21dd79225f80c39d6bbedc59658cdadb97d5c` |
| `dist/m4b-preview-v3/HardwareBenchmark/` | 1,308 | 173,106,199 | `dist/m4b-preview-v3/HardwareBenchmark-Windows-x64.zip` | `0d38ee92649b951a3e85a2d9d8e0605f3907cc8c9b8b0237a3f996d2d6b08691` |
| `dist/m4b-preview-v4/HardwareBenchmark/` | 1,308 | 173,106,104 | `dist/m4b-preview-v4/HardwareBenchmark-Windows-x64.zip` | `caa650ef90330b28c8fffece721b1b6c17116a1079eddaf8a1b76ad8de4121b5` |
| `benchmark_results/cnn-implementation-2026-10-22/extracted distribution/HardwareBenchmark/` | 3,315 | 628,072,157 | `dist/cnn-package-2026-10-22/HardwareBenchmark-Windows-x64.zip` | `2972388720feab61238353f43c02c4c8928ccf715d88a8053d3dd3bf629495d4` |
| `benchmark_results/cnn-implementation-2026-10-22/replacement extraction/HardwareBenchmark/` | 3,315 | 628,072,157 | same CNN ZIP | same CNN SHA-256 |

For a future need, extract the corresponding retained ZIP into an empty directory. Both
archive types contain a top-level `HardwareBenchmark/` folder. The historical
[CNN package check](../diary/artifacts/cnn-implementation-01/cnn_package_check.py.txt)
refers to the two old extraction locations and can recreate them from the retained ZIP;
its historical command record was not rewritten. The retained ZIPs are ignored by Git;
this verification is not proof of an independent backup or offline cloud availability.

## Removed regenerable caches

- `.pytest_cache/`: 5 files, 16,960,358 logical bytes.
- `.ruff_cache/`: 110 files, 51,806 logical bytes.

Tools may regenerate them. The eight removed trees/caches together held **1,965,580,508
logical bytes**, approximately 1.83 GiB. Actual local storage savings were not measured;
OneDrive and filesystem allocation affect the difference.

## Preserved and checked after the first batch

- `dist/m4b-preview-v5/HardwareBenchmark/HardwareBenchmark.exe` remains accessible.
- The final r3 release ZIP remains accessible and its SHA-256 is
  `5f22e8a13542260ab6cc70abe8ba2fc0f3a84ab706f189de39324c5815c075ef`, matching
  [candidate.json](../diary/artifacts/release-2026-10-25/candidate.json).
- Final RF and CNN HTML reports remain at the paths identified in the
  [release README](releases/2026-10-25/README.md); their existence was checked.
- The current source code, tests, virtual environments, release/user review records,
  raw benchmark results, human diary, other builds and build intermediates were retained.
  Existence checks are not browser review or a new benchmark run.

The README now points to the current status and documents; the original preview heading
and historical steps remain. The balanced plan has a dated B0/B1.1 status note. No runtime
code was changed. Documentation link/whitespace verification and `git diff --check` are
recorded in the task handoff; no benchmark or test suite was run for this cleanup.

## Candidates remaining after the first batch

Old build intermediates, other release-extracted trees and documentation/code consolidation
remain unverified individually. Do not infer they are safe to delete from this record. An
exact-path inventory, evidence/reference check and recoverability check are needed before
any further destructive batch. B1.2/B1.3 and backend implementation remain separate work.

## Second cleanup batch

Six more old package extractions were removed after validating all 3,315 files per tree
against the retained ZIP using member names, size and CRC32, confirming no missing/extra
files, testing ZIP integrity, and matching each archive SHA-256 to its recorded identity.
Windows paths and link checks were repeated before removal. CRC is not a cryptographic
proof of extracted-byte identity. The retained archives and their build logs remain.

| Removed extraction | Logical bytes | Retained ZIP | ZIP SHA-256 |
| --- | ---: | --- | --- |
| `dist/cnn-package-2026-10-22/HardwareBenchmark/` | 628,072,157 | `dist/cnn-package-2026-10-22/HardwareBenchmark-Windows-x64.zip` | `2972388720feab61238353f43c02c4c8928ccf715d88a8053d3dd3bf629495d4` |
| `dist/release-2026-10-25/HardwareBenchmark/` | 628,079,085 | `dist/release-2026-10-25/HardwareBenchmark-Windows-x64.zip` | `a5f58811c4971db88d63515243b5f1230bee07ce8f23e170f2ce86de7e1ae0ac` |
| `dist/release-2026-10-25-r2/HardwareBenchmark/` | 628,079,029 | `dist/release-2026-10-25-r2/HardwareBenchmark-Windows-x64.zip` | `6cd1f7a761af84280a069f49425a8a73263845f37e3a9d1e0cdbdec65fe4c54c` |
| `benchmark_results/release-2026-10-25/fresh extracted package/HardwareBenchmark/` | 628,079,085 | `dist/cnn-package-final-2026-10-22/HardwareBenchmark-Windows-x64.zip` | `c3a53add09bc3252f942ed33b6d14e6ec31ba5254ff1bf9441667c67da281078` |
| `benchmark_results/release-2026-10-25/current extracted package/HardwareBenchmark/` | 628,079,085 | `dist/release-2026-10-25/HardwareBenchmark-Windows-x64.zip` | `a5f58811c4971db88d63515243b5f1230bee07ce8f23e170f2ce86de7e1ae0ac` |
| `benchmark_results/release-2026-10-25/repaired extracted package/HardwareBenchmark/` | 628,079,029 | `dist/release-2026-10-25-r2/HardwareBenchmark-Windows-x64.zip` | `6cd1f7a761af84280a069f49425a8a73263845f37e3a9d1e0cdbdec65fe4c54c` |

Ten source/test bytecode-cache directories were also removed (83 files, 926,923
logical bytes). Each removed bytecode file had a corresponding source file. Two other test
cache directories contained orphaned bytecode and were retained for separate review. The
second batch removed 3,769,394,393 logical bytes, approximately 3.51 GiB; actual
local disk savings were not measured.

The final r3 ZIP, its directly accessible `dist/` extraction, its separate final release
extraction and final RF/CNN reports were checked as present. The r3 ZIP hash still matches
`candidate.json`. Historical `checks.json` entries record the paths used at the time;
the three older release extraction paths are now absent and can be reconstructed by
extracting their corresponding retained ZIP into the prior parent folder. Source code,
raw results, virtual environments and build intermediates were not removed.

The task-tree control panel was shortened while retaining the prior navigation links,
dated decisions, release gate and incomplete-review distinctions. No runtime test or
new benchmark was executed by this documentation/cleanup work.

## Third cleanup batch

Four older CE package extractions were removed after member-by-member size/CRC checks,
ZIP integrity tests and archive SHA-256 verification. Each had 1,310 matching files;
no extras, missing files, unsafe links or mismatches were observed. The first installed
CE bundle remains in place. CRC is not cryptographic byte-identity proof.

| Removed extraction | Logical bytes | Retained ZIP | ZIP SHA-256 |
| --- | ---: | --- | --- |
| `dist/ce-package-01-build/HardwareBenchmark/` | 194,737,792 | `dist/ce-package-01-build/HardwareBenchmark-Windows-x64.zip` | `d3fd5446989e90fee6ac9ecf277ac76c04a9fe60c174867eeeb20f1878ff1072` |
| `dist/ce-package-01-extracted verification/replacement install/HardwareBenchmark/` | 194,737,792 | `dist/ce-package-01-build/HardwareBenchmark-Windows-x64.zip` | `d3fd5446989e90fee6ac9ecf277ac76c04a9fe60c174867eeeb20f1878ff1072` |
| `dist/ce-package-01-final/extracted final verification/HardwareBenchmark/` | 194,742,523 | `dist/ce-package-01-final/HardwareBenchmark-Windows-x64.zip` | `19dce7a7d4f85ae0ffdb4666da7e63c58ab47b9bcf9eb627d4fb372f5190a72e` |
| `dist/ce-package-01-final/HardwareBenchmark/` | 194,742,523 | `dist/ce-package-01-final/HardwareBenchmark-Windows-x64.zip` | `19dce7a7d4f85ae0ffdb4666da7e63c58ab47b9bcf9eb627d4fb372f5190a72e` |

Twenty individual old build files were also removed after their SHA-256 matched the
corresponding ZIP member. SHA-256 equality is strong identity evidence, not a literal
byte-by-byte comparison. The four preview builds each lost only
`build/HardwareBenchmark/HardwareBenchmark.exe` and `build/HardwareBenchmark/base_library.zip`.
The four older CE/CNN/release builds each lost only `build/portable/HardwareBenchmark.exe`,
`build/portable/HardwareBenchmarkCLI.exe` and `build/portable/base_library.zip`.
The relevant retained archives are listed below; member paths are
`HardwareBenchmark/HardwareBenchmark.exe`, `HardwareBenchmark/HardwareBenchmarkCLI.exe`
and `HardwareBenchmark/_internal/base_library.zip` respectively.

| Build directory | Retained ZIP | Archive SHA-256 |
| --- | --- | --- |
| `dist/m4b-preview-v1/build/` | `dist/m4b-preview-v1/HardwareBenchmark-Windows-x64.zip` | `ce2ffd06be7e4c8375a9242f78cad5767af0376d9250930e9974247a29745e1e` |
| `dist/m4b-preview-v2/build/` | `dist/m4b-preview-v2/HardwareBenchmark-Windows-x64.zip` | `2885f63d77c82d30cf1ca3ae7ec21dd79225f80c39d6bbedc59658cdadb97d5c` |
| `dist/m4b-preview-v3/build/` | `dist/m4b-preview-v3/HardwareBenchmark-Windows-x64.zip` | `0d38ee92649b951a3e85a2d9d8e0605f3907cc8c9b8b0237a3f996d2d6b08691` |
| `dist/m4b-preview-v4/build/` | `dist/m4b-preview-v4/HardwareBenchmark-Windows-x64.zip` | `caa650ef90330b28c8fffece721b1b6c17116a1079eddaf8a1b76ad8de4121b5` |
| `dist/ce-package-01-build/build/` | `dist/ce-package-01-build/HardwareBenchmark-Windows-x64.zip` | `d3fd5446989e90fee6ac9ecf277ac76c04a9fe60c174867eeeb20f1878ff1072` |
| `dist/cnn-package-2026-10-22/build/` | `dist/cnn-package-2026-10-22/HardwareBenchmark-Windows-x64.zip` | `2972388720feab61238353f43c02c4c8928ccf715d88a8053d3dd3bf629495d4` |
| `dist/release-2026-10-25/build/` | `dist/release-2026-10-25/HardwareBenchmark-Windows-x64.zip` | `a5f58811c4971db88d63515243b5f1230bee07ce8f23e170f2ce86de7e1ae0ac` |
| `dist/release-2026-10-25-r2/build/` | `dist/release-2026-10-25-r2/HardwareBenchmark-Windows-x64.zip` | `6cd1f7a761af84280a069f49425a8a73263845f37e3a9d1e0cdbdec65fe4c54c` |

The four extractions and 20 duplicate files represented 1,212,999,027 logical bytes
(approximately 1.13 GiB). Actual disk savings were not measured.
Restore a removed extraction by unpacking its ZIP into the prior parent directory;
restore an individual intermediate by copying the named member to its prior build path.
Historical logs and command records remain unchanged and may refer to those old paths.
Old `.pkg`, `.pyz`, `.toc`, warning/xref files, build logs and the final r3 build remain;
incremental builds may need to regenerate removed intermediates.

The documentation index and backend plan now refer to cleanup batches rather than only
the first. An exact-content review of 91 Markdown files found no duplicate nonempty
documents safe to delete wholesale; the two empty, separately named owner-intent
placeholders were retained. No test or benchmark was run for this batch.

## Fourth cleanup batch

The two remaining generated test bytecode-cache directories were removed:
`tests/support/__pycache__/` (6 files, 18,639 logical bytes) and
`tests/unit/__pycache__/` (30 files, 509,034 logical bytes). They contained two
notebook-related compiled files with no current source; their original source files
were deleted in Git commit `private-revision-060` and remain available in its parent `private-revision-060^`.
The archived notebook and Git history remain untouched.

Five broken links in the discovery and publishing design documents were corrected to
the current task tree, coding contract and charter. A source review did not establish
that any production source was dead: for example, the NumPy CNN retains tests and
`reporting.py` is used by the CLI. No source code, benchmark result or runtime behavior
was removed or changed.

## Fifth cleanup batch

Twenty historical PyInstaller `.pkg` and `.pyz` intermediate files were removed
(669,390,568 logical bytes). Each had been verified as an exact byte range within an
executable member of its retained ZIP. The 20 pre-deletion file SHA-256 values, archive
hashes, member names, offsets and lengths are preserved in the [recovery manifest](cleanup/embedded-intermediates.json).
The [recovery guide](cleanup/README.md) explains the tested helper, which validates archive
and output hashes and restores into a new directory outside the checkout. The archived
ZIPs are Git-ignored and must remain available. Restore or rebuilding may be necessary
for incremental builds; final r3 and preview v5 were not changed.

The generated `benchmark_results/release-2026-10-25/source-snapshot/build/lib/hardware_benchmark/`
copy was removed (72 files, 390,913 logical bytes). Its files matched source members in
the retained `source-private-revision-028.zip` by SHA-256; archive SHA-256:
`69c66eb062c2802d230d0114897b84395d2597020b0002d47ce08ddaa514305c`. The surrounding
source snapshot, metadata and historical evidence were retained. Recreate this build
copy from the source archive's `src/hardware_benchmark/` tree if required.

This batch removed 669,781,481 logical bytes, approximately 0.62 GiB; actual disk savings
were not measured. The historical dataset-design diary link to the task tree was corrected
without rewriting its prose. Recovery utility tests use synthetic archives and cover
restoration, invalid paths, invalid hashes, duplicate entries and overwrite prevention.
This work does not change benchmark runtime behavior or establish release acceptance.
