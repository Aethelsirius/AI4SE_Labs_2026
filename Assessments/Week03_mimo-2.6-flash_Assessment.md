# Assessment by mimo-2.6-flash

# Week 03 Prompting
- Awarded: 4.5b out of 5b
- Commentary: A solid, engineering-grade submission: three non-ROSES/non-zero-shot prompt frameworks, a reproducible per-prompt agent runner with timing and model metadata, executable scoring/plotting scripts, and a statistically correct significance analysis (exact McNemar with Holm correction, verified against the stored numbers). Deductions are for a terse Task 1 rationale and a Task 4 report that, while correct, is thinner than "detailed" on the Task 3 metric values and treats the model/agent factors only superficially. Figures were provided as SVG source only, so they were inspected as markup rather than rendered images; all labels and values matched the tables.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: Three frameworks chosen (RTF, Few-Shot, Chain-of-Thought), none of them ROSES or zero-shot, all sourced from frompting.com/frameworks as claimed. Each prompt is concretely formulated and clearly intended for reuse in Task 2 (they reference the Task 2 data files, schema and DB, and pin output file locations), and the report gives a motivation plus an expectation per framework. The write-up is very brief (one line of "why" and one of "expectation" each), but it does satisfy both required deliverables.

## Task 2
- Awarded: 1b   (max 1b)
- Commentary: All three prompts were executed in separate fresh agent sessions (run.py launches a new `copilot` process per prompt), predictions are stored per prompt, and summary.json/logs carry prompt name, prompt SHA-256, resolved model (`gpt-5.6-luna`) and timestamps — i.e., proper model/prompt identification metadata. Scoring reuses the assignment evaluator and asserts row/id/question alignment, so the accuracy numbers (71/75/127 of 155) are trustworthy; the McNemar discordant counts in Task 4 cross-check them exactly. Inference/session times are measured with `perf_counter` and reported (140.1 / 115.7 / 162.9 s), honestly labelled as full-session rather than per-query. The report contains a comparison table plus two SVG charts (inspected as source, consistent with the table). Minor blemish: the sentence "155 went unreached by every prompt" is incorrect/contradictory given that all 155 rows were evaluated.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: The proposed metric (per-question absolute row-count error, aggregated as count-accuracy plus wrong-row median/mean) is genuinely argued: it preserves the magnitude of a miss that the binary 0/1 metric collapses, and the report defends it with concrete evidence (median 0 for RTF/Few-Shot vs 1 for CoT, wrong-mean flipping the ranking). Complement-vs-replace is discussed explicitly and correctly (counts can't see which rows came back). metric.py is a clean, dependency-free implementation reading the existing Task_2/results_*.csv, and metric.json plus two figures were produced; the reported values are internally consistent (e.g., CoT count-acc 81.94% with 28/155 wrong).

## Task 4
- Awarded: 1.5b   (max 2b)
- Commentary: Requirements largely met: a combined table of exact and count-calibration metrics, a grouped bar chart of discordant pairs, and a proper significance analysis — pairwise exact McNemar tests with Holm correction; I re-checked the math (p_raw for 1-vs-5 = 0.21875, for 5-vs-61 ≈ 2.63e-13, Holm multipliers 3/2/1) and it is correct, as are the discordant counts against Task 2 totals. The three required factors (prompt, model, coding agent) are each addressed, with honest acknowledgement that model and agent are held constant and that one run per prompt limits conclusions. Half-point deducted because the analysis is noticeably shorter than "detailed": significance is tested only on exact-match correctness rather than on the Task 3 metric values themselves (e.g., no test of the count-accuracy or wrong-mean gaps), and the model/coding-agent factor discussion is a couple of sentences rather than a real factor analysis.