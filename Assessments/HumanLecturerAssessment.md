# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: CoT and few-shot are nice choices outside the frameworks that only define prompt structure; look up think tags as alternative way to prompt the model to reason

## Task 2
- Awarded: 1b
- Commentary: visualisations nice; look up violin plots - can be nice for individual inference times; good point about single attempt and single pass; careful about black font in plots, when other text is white

## Task 3
- Awarded: 1b
- Commentary: a simple, yet nice idea; easily helps us navigate severity of errors, especially outliers

## Task 4
- Awarded: 1b
- Commentary: analysis is okay; but for significance in differences statistical tests should be used (consider parametric and non-parametric types)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: you're first to use nix, it's always nice to see something a bit different; 4-layer quality control per single iteration is superb; good that you cap iteration count; design choices section in report is much appreciated; some extra features about the output document I appreciate - preface, remark about AI generation, glossary, overview, keywords (pretty unique), area (but this should be also field of each requirement, not just heading - when you look at a specific requirement and want to know its area, you have to scroll upwards and hope that you visually do not miss a heading), coverage appendix (pretty interesting), review log; character-wise checks of quotes are nice anti-hallucation guard (i.e. anti-'bullshit', as per 'ChatGPT' is bullshit); map-reduce with Send is nice; cool that your output is also stored as a JSON for later automated processing
- Breakdown:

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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: satisfying workflow - analyse the requirements first, then repeatedly dive into more detail for each proposal, finalise with a decision; do not hesitate to ask about specific details you do not understand or find suspicious

## Task 2
- Awarded: 1.5b
- Commentary: you were a bit plain and unspecific, but you achieved your goal; nice touch about specific diagrams; ADR goes into great detail about the selected architecture, that is nice; I particularly endorse the explicit justification section

## Task 3
- Awarded: 2b
- Commentary: the skill briefly states the workflow, the quality/style/... sections are nicely particularly detailed; nice that you observed some improvements in quality; exact and fair time comparison is difficult to make; in general, when you spend a lot of time and prompts solving a problem in a session, you can save it as skill, a new session with different instance of the same problem should then cost you much less typing and potentially less interaction (depending on task); the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on