# Evidence and reproduction scope

Study IDs: `LLM-CONSUMER-2026-001-AB4K-V2` and `LLM-CONSUMER-2026-002-AB-CODE-V1`.

## Pinned provenance

| Component | Revision |
|---|---|
| AB4K execution | `9ff03513469626e8fbb644e2a6223e8945e5fe3e` |
| AB4K analysis | `878da95cbbb7ee13f030ac0a374417d51d977dab` |
| ABCODE generation | `77ca8311d54e8f7aaaf24552a8f0027d7e7761e3` |
| ABCODE evaluator amendment | `199243e232b6a69eec1065692280c23327a4df2c` |
| ABCODE analysis | `af5a598e6f307daf96b668631c5fda801005aadc` |
| ABCODE independent audit | `320d4f2bdec91d047ae316ac9474576d56638fa3` |
| ABCODE original figures | `f483c2244a604d8e22dad9dd3670d33d6b99f470` |
| Combined manuscript source | `8252204d499ffbc2af3019c0b2a08a1a5d1c56cb` |

The original research repository is private; its commit IDs are provenance identifiers, not public source links. The original AB4K throughput and ABCODE correctness results were computed separately.

| Upstream | Pinned revision | Recorded upstream license |
|---|---|---|
| Niko1221/Strata | `0385cd90ced2c14380711f66916cf59e5f7c157d` | MIT |
| unsloth/Qwen4-35B-A3B-GGUF | `9bf175881f7277a5721b020e78d42b0983b07cb1` | Apache-2.0 |
| incoai/Qwen4-35B-A3B-DFlash2 | `c5a9152602aa9af9165e518f1df3aa09688217fe` | Apache-2.0 |
| evalplus/evalplus v0.3.1 | `e5d0ed0bab96280b60b637ec7f15b5e4841b0cb2` | Apache-2.0 |
| HumanEval+ v0.1.10 | `68cd26d53a0dec69f85eafe1f82a2a74155a2bd6` | Apache-2.0 |
| MBPP+ v0.2.0 | `64fc4195b858a17cdfdb3324f0baf37939144e14` | Apache-2.0 |

These are recorded research provenance and license observations, not a claim that the upstream software or weights have been independently rebuilt. No upstream code, benchmark datasets, weights or runtime binaries are redistributed here.

## Experimental evidence digests

| Artifact | SHA-256 |
|---|---|
| AB4K freeze (recorded digest) | `31cda531947b7a81f7408af41f692924c8de18c6d82730c969c52a1860e9e172` |
| AB4K normalized records (canonical digest) | `a371fc8d16922b6e35a60d6a696eec8434267c7fa41b3a0cc3cf732c56bd6a95` |
| ABCODE frozen candidate (canonical JSON) | `92dcf7c812fb0d9968cc7ac6f201a000014120c974a8652a9ac4e3281cfcd268` |
| ABCODE analysis script bytes | `57254a5c0afc18c5fe65d4a43b9e48f4b1d48645a6f45105fd541d190313a653` |
| ABCODE evaluation manifest (canonical JSON) | `fbc94317571490745af603dcdc391cfe5de00021dc9797d148f1631ccfe8134b` |
| ABCODE evaluation outcomes (canonical JSON array) | `b8704bc6e0c32d7af2384c4aadba4fe114939f10ba08de3d863d96accb117fdb` |
| ABCODE evaluation summary file bytes | `a5455ff04ee03a6826166bfd5c05bcea7b1d4f5822ec0fe1237915e6ef5d6c02` |
| ABCODE pairs CSV bytes | `24a95da9c8a302d4ff1e55722d2b02dc90dc9afa27f3f2a993bc1adecfc8dd58` |

The owner-local offline ABCODE audit reported PASS: six hashes, 1,084 outcomes, 542 task pairs, 542 uniform 6 GiB transport controls per arm, strict scoring, CSV consistency and independently recalculated statistics. All 77 completed historical strict outcomes were unchanged. The amended scoring uses no historical 1 GiB results and no new generation. The reviewer did not independently retrieve the raw coding evidence or rerun model/reference code. AB4K numeric and captured-text reviews reproduced the recorded results from their reviewed exports; original SSE and power traces remain local. These checks are analysis/integrity reproduction rather than independent replication of the experiments.

## Aggregate figure data

`figure-data.json` contains the exact aggregate values retrieved from the reviewed AB4K summary and ABCODE figure subset for the eight manuscript charts. The performance median triples are in (median, Q1, Q3) order, with metrics and arms ordered by their arrays. The ABCODE intervals are the recorded paired-task bootstrap intervals; the full raw task order is not included. `render_paper.py` redraws the figures in the manuscript style from these data, not from the original private SVG blobs. No model calls or generated-code execution are involved. Original study hashes above cannot be reverified from this minimal package alone. File-level SHA-256 checks in `SHA256SUMS.txt` apply only to this package.
