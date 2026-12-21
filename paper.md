# Throughput and coding correctness of speculative local LLM inference on consumer hardware

**Adrian Moroianu**  
Independent Researcher  
Version 1.0 | 21 December 2026

**Studies:** LLM-CONSUMER-2026-001-AB4K-V2; LLM-CONSUMER-2026-002-AB-CODE-V1

Independent research report (not peer reviewed). Original manuscript and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), to the extent rights are held by the author.

## Abstract

Local large language model inference is constrained by limited GPU memory and sequential token generation. Two separately frozen paired experiments compared supported Strata native (spec 2) and DFlash2 (spec 6) configurations of Qwen4-35B-A3B UD-Q3_K_XL on a consumer NVIDIA GeForce RTX 4070 Ti SUPER. The performance experiment used a 4,096-token context and ten fixed prompts, completing 240 requests, including 200 measurements and 40 warmups. The equal-prompt geometric B/A ratio of client end-to-end completion throughput was 1.781 for uncached first requests (95% prompt-clustered bootstrap interval 1.671–1.900) and 2.009 for warm repeats (1.869–2.161). A separate coding experiment used an 8,192-token context and 542 matched tasks from HumanEval+ and MBPP+, producing and evaluating 1,084 responses. Strict base-and-plus pass@1 was 90.24% for A and 89.63% for B on HumanEval+ (B−A: −0.61 percentage points; descriptive paired bootstrap interval −3.66 to +2.44), and 75.93% versus 78.04% on MBPP+ (+2.12 points; −1.06 to +5.03). Exact two-sided McNemar tests with Holm correction detected no statistically significant per-suite difference. The coding evaluation required a disclosed post-freeze memory and oracle-accounting amendment applied uniformly to fixed responses. These findings support a throughput advantage on the specified performance workload and describe coding correctness under a separate workload. They establish neither quality equivalence nor task-matched coding acceleration.

**Keywords:** local LLM inference; speculative decoding; consumer hardware; quantization; software correctness; paired experiments; reproducibility.

## 1. Introduction

Speculative decoding proposes candidate tokens and verifies them with a target model, reducing sequential decoding work under appropriate conditions [1]. Block-diffusion approaches extend the proposal mechanism [2]. Theoretical guarantees for particular algorithms do not by themselves establish equivalent outputs, speed, or accuracy for a concrete quantized runtime and configuration. Likewise, functional code correctness requires tests beyond visual inspection of generated text [3–5].

This investigation addresses two separate questions:

- **RQ1:** How does the supported DFlash2 configuration change client-observed completion throughput relative to the supported native configuration on a fixed consumer host?
- **RQ2:** Do those configurations differ in single-attempt functional coding correctness on two fixed test suites?

This study distinguishes complete configuration effects from the isolated contribution of the drafting algorithm. Performance and correctness use different context limits, budgets and tasks; their results are interpreted jointly only at the level of complementary evidence, not as one task-matched speed–accuracy experiment.

## 2. Hardware, software and design

| Component | Configuration |
|---|---|
| GPU | NVIDIA GeForce RTX 4070 Ti SUPER; 16,376 MiB reported memory |
| CPU | AMD Ryzen 7 7800X3D; 16 logical processors |
| RAM | 32 GB nominal |
| OS | Windows 11 build 26300; High performance power plan |
| Driver | NVIDIA 610.88 |
| Runtime | Strata engine 0.1.77, build 0385cd90c |
| Target | Qwen4-35B-A3B, UD-Q3_K_XL; pinned GGUF artifacts |
| A (reference) | 12gb engine preset, DFlash2 off, native spec 2 |
| B (comparison) | 12gb preset, pinned DFlash2 pack, spec 6, confidence 0.35, fallback none |

Both arms use the same prepared target model artifacts. The 12gb preset does not imply a physical 12 GB GPU. Native spec 2 is not a proven absence of all speculative activity. Runtime, target and drafter artifact identities were recorded at pinned revisions; installed binary reproduction from source was not independently established.

| Design | Performance (AB4K) | Coding (ABCODE) |
|---|---|---|
| Context limit | 4,096 | 8,192 |
| Completion cap | 1,024 tokens | 4,096 tokens |
| Workload | 10 fixed prompts, five categories | 164 HumanEval+ and 378 MBPP+ tasks |
| Main endpoint | End-to-end reported completion tokens/s | Strict base-and-plus pass@1 |
| Pairing unit | Prompt, cache condition, repetition | Task |
| Observations | 200 measured + 40 warmups | 1,084 fixed responses |
| Matched pairs | 100 measurement pairs | 542 task pairs |
| Uncertainty | Prompt-clustered bootstrap | Matched-task bootstrap |
| Hypothesis test | None specified for primary ratio | Exact McNemar; Holm across suites |

The experiments requested temperature zero and concurrency one. ABCODE additionally requested top_p 1, seed 20261219 and a 1,024-token reasoning budget. These settings are not proof of deterministic native execution or repeated-sampling equivalence.

## 3. Experiment 1: throughput

### 3.1 Methods

The fixed English corpus consists of two prompts each for code generation, debugging, mathematical reasoning, structured extraction and technical explanation. Five paired first-request repetitions and five matched warm repetitions were collected per prompt. Warm repetitions followed two warmups per arm. Balanced starting-arm order, a deterministically shuffled schedule, 60 paired blocks and 120 fresh server sessions were used. An uncached first request requires zero reported prompt-cache tokens; it is not a disk-cache eviction test. Server loading is excluded from client request latency. Matched arms use identical prompt and cache-token counts.

Let T be client-observed reported completion tokens divided by elapsed streaming request time, including reasoning tokens. For each prompt and condition, average the five matched log ratios log(T_B/T_A). Average the ten prompt-level effects equally and exponentiate. Report B/A by cache condition, with descriptive 95% percentile bootstrap intervals from 10,000 resamples of the ten prompt-level mean log effects (seed 20261218). This avoids treating warm repetitions within a session as independent prompt samples. Pooled arm medians and interquartile ranges are secondary. Energy estimates integrate sampled GPU-board power, approximately 1 Hz, and are exploratory rather than calibrated wall-energy measurements.

### 3.2 Primary findings

All 60 blocks completed on the first attempt. All 240 planned requests were captured; 40 warmups were excluded. The 100 matched measurement pairs comprise 50 per cache condition.

| Condition | Geometric B/A | 95% bootstrap interval | Median A (tokens/s) | Median B (tokens/s) |
|---|---:|---:|---:|---:|
| Uncached first request | 1.781× | 1.671–1.900 | 139.75 | 253.52 |
| Warm repeat | 2.009× | 1.869–2.161 | 150.81 | 305.75 |

![Paired throughput effect estimates](fig1.svg)

*Figure 1. Equal-prompt geometric ratios. Whiskers represent descriptive prompt-clustered 95% intervals; the dashed line denotes parity.*

Every prompt-level effect favored B in both conditions. A subsequent numeric replay of the normalized export confirmed that all 100 individual matched pairs favored B. The uncached individual ratios span 1.355–2.220 and the warm ratios 1.592–2.586. The two cache-stratum estimates have not been compared by a separate interaction test.

![Prompt-level throughput effects](fig2.svg)

*Figure 2. Five matched measurement ratios aggregated within each prompt and condition; no per-prompt intervals are implied.*

### 3.3 Secondary findings

| Pooled median | Uncached A | Uncached B | Warm A | Warm B |
|---|---:|---:|---:|---:|
| Request duration (s) | 7.065 | 3.761 | 6.716 | 3.307 |
| First visible content delta (s) | 3.905 | 2.209 | 3.557 | 1.790 |
| First reasoning delta (s) | 0.218 | 0.224 | 0.056 | 0.057 |
| Estimated GPU-board energy (J/token) | 1.117 | 0.567 | 1.208 | 0.584 |

![Absolute client throughput](fig3.svg)

*Figure 3. Pooled medians and IQRs, 50 measured requests per arm and condition; the matched primary estimand is in Figure 1.*

![Client request latency](fig4.svg)

*Figure 4. Request duration medians and IQRs; model loading is excluded.*

![Exploratory GPU-board energy](fig5.svg)

*Figure 5. Sampled board energy per token, pooled medians and IQRs; exploratory only.*

Energy estimates have limited temporal resolution: 37/200 measurements have fewer than two in-request samples. In post hoc paired analysis, geometric board-energy-per-token ratios B/A were 0.515 uncached and 0.476 warm; requiring at least two samples for both arms yielded 0.510 and 0.509 with 40 pairs per condition and excluded both short JSON prompts. That restriction changes the workload. No calibrated system energy-saving claim follows.

### 3.4 Output variation and token accounting

The performance experiment did not score coding correctness. In each arm and condition, 40 of 50 responses reached the 1,024-token cap, totaling 160/200. Identical finish reasons for all matched pairs did not imply identical text: 18/100 pairs had exactly identical visible content and 14/100 had identical visible and reasoning strings. None of the 80 length-limited pairs had identical visible content. The separate captured-text audit reproduced these flags; text also varied within the native arm.

In 143/200 measurements, reported reasoning-token count was 529 and engine decode-field discrepancies co-occurred with a captured wrap-up marker. Pinned-source review and observed token-count gaps were consistent with server-added reasoning closure; exact native token IDs and installed source byte identity were not established. An inferred sensitivity subtracting 18 tokens from affected API completion counts yielded geometric ratios 1.780616 uncached and 2.009206 warm, leaving all 100 pairs in favor of B. This is post hoc accounting sensitivity, not a measured native-token endpoint. The original throughput metric and intervals remain primary.

Further details and exact scope are preserved in the AB4K manuscript, record-level review, and captured-text review (private working documents).

## 4. Experiment 2: functional coding correctness

### 4.1 Methods

HumanEval+ v0.1.10 (164 tasks) and MBPP+ v0.2.0 (378 tasks) provide the fixed workload. The pinned underlying evaluator and sanitizer are EvalPlus v0.3.1 (commit e5d0ed0bab96280b60b637ec7f15b5e4841b0cb2). Dataset release revisions are recorded in the study configuration; the actual campaign freeze and amendment, rather than draft authorization fields, govern execution.

The paired plan specifies 36 task blocks, balanced starting-arm assignment and fresh processes per arm per block, independent chats and concurrency one. Each task receives one response per arm. No response selection is performed. Generation is frozen before scoring, and model-generated Python is evaluated in a bounded isolated container rather than directly on the host. Output eligibility and sanitizer behavior are held constant across arms. Strict primary success requires an eligible nonempty solution that passes both base and plus checks; strict base success is secondary. Infrastructure errors block completion rather than becoming model failures.

### 4.2 Disclosed post-freeze evaluation amendment

The original 1 GiB evaluation stopped after 77 completed outcomes when Mbpp/255 hit a container memory limit. A trusted reference reproduced the issue. At 4 GiB that reference passed but peaked at approximately 4028 MiB. A 6 GiB reference preflight completed all 542 workers, with peak 4030.43 MiB; 541 references passed and HumanEval/32 exposed a success-accounting defect in the pinned find_zero branch. The minimal correction records successful checks and advances progress before continuing. A mixed positive/negative control and the affected reference (100 base and 788 plus checks) passed after correction.

The amendment uses uniform 6 GiB limits and corrected accounting for both arms; it preserves the original 1,084 captured responses and does not include historical 1 GiB scores. The decision occurred after scoring began and is not part of the original frozen evaluation specification. All 77 completed historical strict outcomes were unchanged in descriptive comparison. This cannot establish the counterfactual 1 GiB results for unscored tasks or isolate the two amendments' individual effects. The amendment source revision and evidence digests are recorded in the accompanying evidence note.

### 4.3 Statistical analysis

The primary endpoints are separate per-suite strict pass@1 rates and paired B−A percentage-point differences. For each task, the difference in binary success is −1, 0 or +1. Resample matched task differences 10,000 times with replacement, independently resetting the seed to 20261219 per suite; use linear-interpolated 2.5th and 97.5th percentiles. The intervals are descriptive for these benchmark populations, not simultaneous multiplicity-adjusted intervals. Exact two-sided McNemar tests use discordant pairs, with Holm correction across the two primary suites at alpha 0.05. Secondary base-only and pooled results are descriptive. No equivalence or noninferiority margin was specified.

### 4.4 Primary findings

All 1,084 responses were evaluated with 542 complete pairs and stop finish reasons. No new generation was performed for the amended scoring or analysis.

| Suite | Tasks | A strict pass@1 | B strict pass@1 | B−A (pp) | 95% interval (pp) | Exact p | Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|
| HumanEval+ | 164 | 148 (90.24%) | 147 (89.63%) | −0.61 | [−3.66, 2.44] | 1.0000 | 1.0000 |
| MBPP+ | 378 | 287 (75.93%) | 295 (78.04%) | +2.12 | [−1.06, 5.03] | 0.2430 | 0.4860 |

![Strict coding correctness](fig6.svg)

*Figure 6. Strict success rates on a common zero-based scale.*

![Paired coding correctness effects](fig7.svg)

*Figure 7. Paired percentage-point differences, descriptive 95% intervals and Holm-adjusted p-values.*

Neither primary null hypothesis was rejected. The result does not imply equivalent quality or exclude materially different effects.

| Suite | Both pass | A only | B only | Both fail | Agreement |
|---|---:|---:|---:|---:|---:|
| HumanEval+ | 144 | 4 | 3 | 13 | 95.73% |
| MBPP+ | 273 | 14 | 22 | 69 | 90.48% |
| Pooled (descriptive) | 417 | 18 | 25 | 82 | 92.07% |

![Paired coding discordance](fig8.svg)

*Figure 8. Discordant pairs by successful arm; concordant counts are given in the table above.*

B passes 25 tasks that A fails; A passes 18 tasks that B fails. Similar aggregate scores do not imply identical task behavior.

### 4.5 Secondary results and sensitivity

| Outcome | A | B | B−A (pp) |
|---|---:|---:|---:|
| HumanEval+ base | 159/164 (96.95%) | 157/164 (95.73%) | −1.22 |
| MBPP+ base | 350/378 (92.59%) | 355/378 (93.92%) | +1.32 |
| MBPP+ strict, excluding Mbpp/793 | 286/377 (75.86%) | 294/377 (77.98%) | +2.12 |
| Pooled strict | 435/542 (80.26%) | 442/542 (81.55%) | +1.29 |

Mbpp/793 has zero plus cases; the full primary denominator remains 378, with the 377-task result a coverage sensitivity only. Strict functional failures total 107 (A) and 100 (B); plus timeouts total three and two. Base and plus failures overlap. The full ABCODE manuscript (private working document) contains scoring counts and evidence hashes.

## 5. Discussion

The throughput experiment consistently favors B on its specified 4K workload, with roughly 1.8× uncached and 2.0× warm geometric throughput ratios. The coding experiment finds a slightly lower observed strict rate on HumanEval+ and a higher observed rate on MBPP+ for B; neither difference was statistically significant after Holm correction. These are complementary findings, not a demonstrated quality-preserving speedup on the same coding tasks.

The results do not isolate DFlash2 from other configuration changes, establish an output-distribution equivalence guarantee, or establish that a specific noninferiority margin is satisfied. One quantized model, one host and fixed workloads limit external validity. The performance endpoint includes reported reasoning tokens, most measured requests hit their generation cap, and exact native token identity is not proven. The coding experiment has one response per task and arm, public benchmark contamination is possible, and its amended oracle and memory limit preclude direct unmodified leaderboard parity. Neither test suite represents all possible real-world coding tasks. Energy results are exploratory; no physical 12 GB, long-context scaling or multi-user throughput claim is supported.

Future research could prospectively specify a noninferiority margin with adequate precision, repeat independent generations, measure speed and correctness on the same tasks, and vary hardware, context length and quantization. These are proposed future studies, not prerequisites for reporting the completed experiments.

## 6. Reproducibility and evidence availability

| Evidence | Pinned revision |
|---|---|
| AB4K execution | 9ff03513469626e8fbb644e2a6223e8945e5fe3e |
| AB4K analysis | 878da95cbbb7ee13f030ac0a374417d51d977dab |
| ABCODE frozen generation | 77ca8311d54e8f7aaaf24552a8f0027d7e7761e3 |
| ABCODE evaluation amendment | 199243e232b6a69eec1065692280c23327a4df2c |
| ABCODE analysis | af5a598e6f307daf96b668631c5fda801005aadc |
| ABCODE independent audit | 320d4f2bdec91d047ae316ac9474576d56638fa3 |
| ABCODE figure checkpoint | f483c2244a604d8e22dad9dd3670d33d6b99f470 |

AB4K numeric estimates and intervals were independently replayed from normalized observations, and a separate review reproduced captured-text hashes and comparisons. Original raw SSE and sampled power traces remain local. ABCODE committed evaluation and analysis implementations were reviewed and a separate standard-library audit was authored; owner-local execution returned PASS for all six recorded hashes, 1,084 item records, 542 task pairs, uniform per-arm 6 GiB transport controls, strict scoring, CSV consistency and independent statistical recalculation. The raw local coding evidence was not independently retrieved and model/reference code was not independently rerun. Thus these are integrity and analysis reproduction checks, not independent experimental replications.

All eight repository figures are deterministic SVGs generated from aggregate data. The five AB4K figures passed independent byte-level and visual checks recorded in their figure README. For ABCODE, remote renderer outputs matched the three committed SVGs; owner-local execution confirmed aggregate equality with the audited summary, pairs CSV hash and exact SVG reproduction via CMD. The figures in this manuscript were redrawn from the same verified aggregate values for typesetting. The accompanying figure-generation source and aggregate data describe these figures; they are not byte-identical copies of the original repository SVG files.

The original experimental repository and raw evidence remain private. The accompanying release package contains this manuscript, figure SVGs, figure-generation and typesetting source, chart-ready aggregate data, and an evidence note with source revisions and digests. It excludes original model responses, raw SSE and power traces, benchmark datasets, runtime binaries and model weights, as well as the original Git history. The package supports aggregate figure reproduction but not an independent replay of raw evaluation records or a full experimental replication. In particular, the task-order-dependent bootstrap draws cannot be reproduced exactly from aggregate counts alone. No new inference is required to regenerate the figures.

## 7. Conclusion

In two separately frozen paired benchmarks on consumer hardware, the evaluated DFlash2 configuration substantially increased client-observed throughput in the performance workload. In the separate functional coding workload, no statistically significant per-suite correctness difference was detected after adjustment. The configuration shows promising local-inference behavior within the measured conditions, while quality equivalence, generalization and task-matched acceleration remain unestablished. The transparent amendment record, paired analyses and reproducibility checks are central to interpreting the evidence.

## AI assistance and author responsibility

ChatGPT (OpenAI) was used extensively to assist with study design, implementation of the benchmark and audit scripts, statistical analysis and review, figure generation, manuscript drafting and editing. The author directed the project, operated the local experimental environment, supplied the execution evidence and made the study and release decisions. AI assistance is disclosed as a tool contribution, not authorship. The author is responsible for the final manuscript and its claims.

## References

[1] Leviathan, Y., Kalman, M., & Matias, Y. (2023). Fast Inference from Transformers via Speculative Decoding. *ICML*, PMLR 202, 19274–19286. [Publisher](https://proceedings.mlr.press/v202/leviathan23a.html).

[2] Chen, J., Liang, Y., & Liu, Z. (2026). DFlash: Block Diffusion for Flash Speculative Decoding. *ICML*, PMLR 306, 15343–15355. [Publisher](https://proceedings.mlr.press/v306/chen26bv.html).

[3] Chen, M., et al. (2021). Evaluating Large Language Models Trained on Code. arXiv:2107.03374. [Preprint](https://arxiv.org/abs/2107.03374).

[4] Austin, J., et al. (2021). Program Synthesis with Large Language Models. arXiv:2108.07732. [Preprint](https://arxiv.org/abs/2108.07732).

[5] Liu, J., Xia, C. S., Wang, Y., & Zhang, L. (2023). Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation. *NeurIPS 36*. [Publisher](https://proceedings.neurips.cc/paper_files/paper/2023/hash/43e9d647ccd3e4b7b5baab53f0368686-Abstract.html).

Pinned runtime, model, drafter and dataset provenance is recorded in the accompanying EVIDENCE.md. The DFlash paper is methodological background, not independent validation of the tested DFlash2 implementation.

