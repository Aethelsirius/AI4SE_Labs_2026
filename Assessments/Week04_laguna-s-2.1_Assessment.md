# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission is a mature LangGraph agentic network (`agent_network.py` + `ingest.py` + `check_output.py`) that ingests a heterogeneous corpus and emits a single structured requirements specification (`output/requirements.md`) backed by a traceable state (`output/state.json`). All five ANS requirements are satisfied by five distinct LLM nodes, several deterministic nodes, a review→consolidate feedback loop, three different models, and the LangGraph framework. All nine OS requirements are addressed by dedicated network elements (deterministic IDs, candidate-ref ledger for completeness, blacklist section, glossary, priority legend, per-requirement tracing with verbatim quotes): the deterministic checker reports 21/21 checks passing, 0 uncovered candidate refs, and every document cited. The only residual weaknesses are spec-level over-merging/overlap flagged by the gpt-6-luna reviewer (recorded in the review log), which the assignment explicitly permits where the network element addressing the spec exists.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - `agent_network.py:617` (`extract_node`), `agent_network.py:742` (`consolidate_batch_node`), `agent_network.py:797` (`consolidate_node`), `agent_network.py:1052` (`adjudicate_node`), `agent_network.py:1170` (`review_node`) — five distinct nodes that each call `chat_json` → `ChatOpenAI.invoke`, so the network has five agentic LLM-invoking nodes (≥3 required).

**ANS2** - `agent_network.py:600` (`ingest_node`), `agent_network.py:682` (`merge_candidates_node`), `agent_network.py:711` (`make_batches_node`), `agent_network.py:764` (`merge_batches_node`), `agent_network.py:881` (`validate_node`), `agent_network.py:1092` (`audit_node`), `agent_network.py:1246` (`render_node`) — purely deterministic nodes operating on the state without any model call (≥1 required).

**ANS3** - `agent_network.py:1236-1239` (`route_after_review`) returns `"consolidate"` (looping back) when the reviewer does not pass and the iteration budget is not exhausted, wired as `add_conditional_edges("review", route_after_review, ["consolidate", "render"])` at `agent_network.py:1392`; deterministic `validate_issues` and `adjudicate_issues` are concatenated and injected into the next `consolidate` revision at `agent_network.py:850-858`, forming a closed review→consolidate feedback loop.

**ANS4** - `agent_network.py:27-32` (`DEFAULT_MODELS`) maps `extract`/`consolidate` → `gpt-5.6-luna`, `adjudicate` → `gpt-5-mini`, `review` → `gpt-6-luna` — three distinct models selected from the lab's allowed model list (≥3 required).

**ANS5** - `agent_network.py:16` imports `StateGraph, END, START` from `langgraph.graph`; `agent_network.py:19-21` imports `Send`; `agent_network.py:1367-1394` (`build_graph`) constructs the network via `StateGraph(State)`, adds typed nodes, and uses `Send`-based map-reduce fan-out (`agent_network.py:612`, `agent_network.py:721`) and conditional edges — implemented in Python's LangGraph framework.

**OS1** - `agent_network.py:1246-1364` (`render_node`) assembles a single Markdown document with a fixed section structure (## 1 Priority scale … ## 7 Review log), and `_write_outputs` (`agent_network.py:1397-1412`) writes it to one `output/requirements.md` file.

**OS2** - `agent_network.py:378` (`_renumber` → `f"REQ-{idx:03d}"`) and `agent_network.py:951`/`agent_network.py:950` (ids assigned positionally in `validate_node`) guarantee unique, well-formed IDs in code rather than by the model; `check_output.py:59-61` independently verifies `len(ids) == len(set(ids))`.

**OS3** - deduplication is enforced by the consolidation prompt's merge rules (`agent_network.py:726-739` for batches, `agent_network.py:772-794` for the global merge), second-opinion duplicate detection by the adjudicator (`agent_network.py:1033-1049`) and reviewer (`agent_network.py:1153-1167`) feeding the loop, and `check_output.py:65-82` verifies no duplicate or near-duplicate (≥0.8 term similarity) requirement names in the output.

**OS4** - every requirement carries `sources: [{"doc_id", "quote", "cands"}]` (`agent_network.py:811-816`); `validate_node` discards any source whose `doc_id` is not in the corpus manifest (`agent_network.py:913-915`) and `_ground_sources` (`agent_network.py:275-280`) re-attaches verbatim quotes; `check_output.py:86-95` confirms every requirement cites a real corpus document.

**OS5** - the consolidation prompts require each requirement to have a ≤8-word `name` and a 2–4 sentence `explanation` (`agent_network.py:732`, `agent_network.py:779`, `agent_network.py:729`); `check_output.py:97-109` verifies each requirement has a priority and ≥15 words of explanation (thin/empty ones are flagged).

**OS6** - `agent_network.py:34-41` (`PRIORITY_SCALE`) is rendered as a legend table in the document (`agent_network.py:1262-1268`), the `CONSOLIDATE_SYSTEM` prompt explains the P1–P4 scale (e.g. `agent_network.py:780`), `validate_node` normalizes priority aliases such as "high"→P2 (`agent_network.py:50-53`, `agent_network.py:906`), and `check_output.py:111-114` verifies the scale legend is present and every requirement carries a P1–P4 value.

**OS7** - a unified glossary is produced by consolidation and merged globally (`agent_network.py:783`, `agent_network.py:971-980`, `agent_network.py:1269-1277`), glossary/keyword shared vocabulary supports consistent language, conflicting requirements are detected by the adjudicator (`agent_network.py:1035`) and reviewer (`agent_network.py:1161`), and `check_output.py:121-130` verifies glossary presence and uniquely-grouped area sections.

**OS8** - a candidate-ref ledger guarantees completeness: every merged candidate keeps a `C####` ref that batch consolidation must cover exactly once (`agent_network.py:731`); dropped refs are re-attached when semantically matching (`agent_network.py:321` `_reattach_uncovered`), otherwise `_materialize_uncovered` (`agent_network.py:394`, used at `agent_network.py:990` and `agent_network.py:1114`) creates a small grounded requirement; `audit_node` reports uncovered refs and untraced docs (`agent_network.py:1141-1141`); the rendered coverage appendix maps every document to the requirements citing it (`agent_network.py:1329-1340`); the final state reports 0 uncovered candidate refs and all 20 documents cited (`output/requirements.md:1267`, `output/state.json`).

**OS9** - discarded candidates are moved to a dedicated blacklist with `category` (from `BLACKLIST_CATEGORIES`: conflicting/nonsensical/irrelevant/superseded/other, `agent_network.py:43`) and a `reason`, with untraceable requirements deterministically demoted there (`agent_network.py:892-901`, `agent_network.py:928-945`, `agent_network.py:473-564` `_sanitize_blacklist`); the document renders section "## 5. Blacklist (discarded candidates)" with category + reason per entry (`agent_network.py:1314-1327`), e.g. `BL-001` in `output/requirements.md:1230`; `check_output.py:136-142` verifies the blacklist section and that every entry has a reason.
