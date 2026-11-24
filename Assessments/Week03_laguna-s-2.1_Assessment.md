# Assessment by laguna-s-2.1

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: The student produced a complete, internally consistent pipeline across all four tasks. Three prompting frameworks (RTF, Few-Shot, CoT) were selected from frompting.com/frameworks, each with a concrete grounded prompt and a defensible rationale. The prompts were executed live against a real SQLite restaurant dataset, with metadata (model, prompt SHA, wall time) captured per session. A novel count-calibration metric was invented, implemented, and interpreted, and a proper paired statistical test (exact McNemar + Holm) was applied to decide which prompt gaps are significant. All deliverables (prompts, predictions, results, metric code, analysis code, JSON data, SVG figures, and reports) are present, consistent, and correctly referenced.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: Three frameworks (RTF, Few-Shot, CoT) were chosen from frompting.com/frameworks, explicitly avoiding ROSES and zero-shot as required. Each is delivered as a data file (rtf.md, fewshot.md, cot.md) containing a concrete, structured prompt grounded in the restaurants schema and dataset, and report.md states the source and explains the rationale and expectations for each. The selection rationale (shortest structure, showing format, forcing stepwise filtering) is sound and clearly tied to the downstream task. Fully complete.

## Task 2
- Awarded: 1b   (max 1b)
- Commentary: The Task 1 prompts were executed via run.py, each run in a fresh session with prompt identification metadata (name, sha256), model resolved, and wall-clock inference time stored in logs. Predictions CSVs (id, question, predicted_sql) were produced for all three prompts, scored live against the assignment evaluator, and summarized in summary.json. plot.py renders accuracy.svg and time.svg visualizations with no hardcoded numbers. report.md presents a comparison table, inference times, and commentary. All outputs and the comparison report are present and accurate.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: An original and well-motivated metric is proposed: count calibration (per-question err = |actual_count - expected_count|, aggregated as count-accuracy, wrong-median, and wrong-mean over mismatched rows only). metric.py implements and computes it from Task 2 results, writes metric.json, and renders two SVGs. The report defends why it fits (the 0/1 original metric hides the size of the miss), explains the ranking flip between wrong-median and wrong-mean, and discusses how it complements rather than replaces the original exact-match metric. Complete and insightful.

## Task 4
- Awarded: 2b   (max 2b)
- Commentary: analyze.py performs an exact McNemar (fair-coin) test per prompt pair with Holm correction over the three pairs, written to statistics.json, and renders a discordant grouped-bar SVG. report.md provides tables and graphs, declares which gaps are significant (RTF vs Few-Shot: no; RTF vs CoT and Few-Shot vs CoT: yes), and explains the differences by considering all three required factors: prompts (CoT explicitly doubles-checks tables and filters), model (identical across runs, so cannot explain gaps), and coding agent (one pass, no repair loop, scattered small misses, Q65 missed by all). Limitations (single runs, no repair rounds) are acknowledged. This is the most thorough and complete task.
