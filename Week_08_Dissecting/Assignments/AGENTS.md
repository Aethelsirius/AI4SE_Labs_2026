# Repository guide

This repository contains independent AI4SE course labs organized by week, not one application. Each task has its own instructions and deliverables; there is no repository-wide build, test, or lint configuration.

## Layout

- `Week_03_Prompting/Assignments/Task_*`: prompt designs, LLM experiment scripts and data, evaluation results, plots, and reports.
- `Week_04_Requirements/Task_1`: a Python/LangGraph requirements-refinement workflow, its input corpus, generated output, and report.
- `Week_05_Designing/Tasks`: architecture exercises, sample requirements data, ADRs, notes, and reports.
- `Week_06_Implementation/Assignments`: the `Task_1/AI4SE_Playground/playground` Python simulation package and its tests; `Task_2`–`Task_5` contain successive repository-RAG scripts, data, and reports. `missing_code.json` describes implementation targets.
- `Week_08_Dissecting/Assignments/Task_*`: coding-assistant analysis and reports; `Task_10_Bonus` contains optional work. Keep reports and related evidence beside their task.
- `Assessments`: course assessment documents.

## Workflow and commands

- Work only on the selected task. Read its `Task_*.md` and any adjacent readme first; use them to identify required outputs and optional work. Keep changes and generated artifacts in that task's directory.
- For Week 04 Task 1, from `Week_04_Requirements/Task_1`:
  ```sh
  nix-shell --impure --run "python agent_network.py --input data/corpus --output output"
  ```
- For Week 06 Task 1 tests, from `Week_06_Implementation/Assignments/Task_1/AI4SE_Playground/playground`:
  ```sh
  python3 -m unittest discover -s tests -q
  ```
  This command runs the package's `unittest` suite.
- Week 06 Tasks 2–4 are standalone preparation steps; run each from its task directory:
  ```sh
  # Task_2
  python3 chunk_repository.py ../Task_1/AI4SE_Playground chunks.json
  # Task_3
  python3 embed_chunks.py build ../Task_2/chunks.json embeddings.json
  # Task_4
  python3 match_embeddings.py ../Task_3/embeddings.json "fix order pricing" --count 5
  ```
- No shared setup, build, or lint command is defined. Use task-specific instructions for dependencies and execution.

## Conventions and constraints

- Python unit tests use the standard-library `unittest` framework, with `test_*.py` files and `test_*` methods under `tests/`. Add focused tests alongside the package code when changing its behavior.
- Assignment reports, input/output data, scripts, and figures are kept with the relevant task; follow nearby naming and formatting rather than imposing a repository-wide convention.
- `.env` files are ignored by the repository. Keep credentials out of source, reports, generated artifacts, and commits.
