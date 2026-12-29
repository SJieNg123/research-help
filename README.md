# Research Help

English | [繁體中文](README.zh-TW.md)

Use these skills to formulate a research question, test its assumptions, set its scope, write a paper and plot results.

## Design principles

1. **Contribution first.** State what readers could learn and which decision that knowledge could change.
2. **Problem before solution.** Check who faces the problem and how well existing methods address it.
3. **Evidence before investment.** Test the assumption most likely to change the decision to proceed.
4. **Minimum sufficient scope.** Keep the smallest design that supports the claim and all evidence needed to test it.
5. **Traceable evidence.** Link each material claim to the source passage, experiment or proof that supports it.
6. **Researcher authority.** The researcher chooses the direction, approves scope and stage changes, and decides when to stop.

## Overall architecture

Start at any step. All records are optional. If a file is missing, the agent first searches available drafts, code, results and decisions. It completes supported work and flags missing or conflicting evidence.

```mermaid
flowchart TD
    A["find-problem"] --> B["validate-problem plan"]
    B -->|Plan and exploratory stage approved| C["check-scope define · EXPLORATORY"]
    C -->|Scope approved| D["Run validation"]
    D --> E["check-scope complete"]
    E -->|Checks remain within budget| D
    E -->|Complete or stopped| F["validate-problem review"]
    F --> Q{"Enough evidence to recommend?"}
    Q -->|Insufficient information| R["List missing evidence"]
    R -->|Evidence available| F
    Q -->|Yes| G{"Recommendation"}
    G -->|Continue validation| B
    G -->|Reformulate| A
    G -->|Proceed| H{"Researcher approves CONFIRMED?"}
    H -->|Yes| I["check-scope define · CONFIRMED"]
    H -->|Pending or declined| J["Keep current stage"]
    I -->|Scope approved| K["Research execution"]
    K --> L["check-scope complete"]
    L -->|Continue| K
    L -->|Stop and write| M["write-paper"]
    L -->|Reassess| N["validate-problem reassess"]
    N --> Q
    G -->|Close| O{"Researcher approves closure?"}
    L -->|Close| O
    O -->|Yes| P["Archive"]
    O -->|Pending or declined| J
    D -.-> T["make-fig"]
    K -.-> T
    M -.-> T
```

Dotted arrows show where you can call `make-fig` on request. If the evidence cannot support a recommendation, the agent lists the missing inputs and leaves the decision open. Resume the review when those inputs are available. This differs from `CONTINUE VALIDATION`, which requires a specific test within budget.

## Available skills

### `find-problem`

The Contribution Test asks what either outcome would teach us, who could use the finding and whether a simpler approach would answer the question. When transferring a technique from another field, check for independent evidence of the need and test whether the technique's assumptions hold in the new setting.

### `validate-problem`

The seven checks cover validity, existence, significance, existing alternatives, headroom, feasibility and contribution viability. Select those that apply to the question. Track when the criteria were set and whether the evidence is independent of the work that shaped the hypothesis.

The four possible recommendations are `PROCEED`, `CONTINUE VALIDATION`, `REFORMULATE` and `CLOSE`. Only `validate-problem` assesses stage transitions. Approving a validation plan alone leaves the stage unchanged. The approved plan governs exploratory criteria, budgets and stopping rules. In this stage, `check-scope complete` reports progress and `validate-problem review` assesses the evidence.

### `check-scope`

In `EXPLORATORY`, limit work to testing the premise. In `CONFIRMED`, plan the evidence needed to support the paper's claims. Apply the Deletion Test by asking what would break if a proposed change were omitted. Classify it as `REQUIRED`, `SUPPORTING`, `BACKLOG` or `REJECT` when the evidence permits.

Compare cumulative changes with the original approved scope and remaining budget. Use the agreed stopping criteria to decide when to return for validation or recommend writing, further work, reassessment or closure.

### `write-paper`

For outlines and major revisions, `write-paper` examines how comparable papers present their findings. Local drafting and polishing skip this survey. Manuscript review checks claims against the approved scope when available. Every operation gives a separate source record with exact locations, identifies claims based only on abstracts and requests a PDF or excerpt when full text is needed.

During a review, `write-paper` checks whether results can be compared, whether sections agree and what the study adds to prior work. For example, it flags a claim about total service latency if the figure measures inference alone. During revision and polishing, it preserves scientific meaning and earlier corrections. It presents any proposed change in meaning for your approval.

### `make-fig`

Plot data or equations with Matplotlib and SciencePlots. The defaults are IEEE style and vector PDF. Choose style, format and column width independently. Raster output uses the requested resolution, then the style setting. If both are absent, use 600 dpi for line art and 300 dpi for other images. For repeated measurements, specify the statistic and any error bars or keep the individual observations. The agent checks the rendered figure and saves the Python script alongside it so you can reproduce the plot.

## Usage and examples

Load the relevant skill folder in your agent. If it supports slash commands, use the examples below. Otherwise, ask it to read the linked `SKILL.md` and give the same operation and context.

| Skill | Purpose and operations | Example |
| --- | --- | --- |
| [find-problem](skills/find-problem/SKILL.md) | Identify the knowledge gap · `explore`, `formulate`, `critique`, `compare` | `/find-problem explore When does a fixed aggregation schedule fail?` |
| [validate-problem](skills/validate-problem/SKILL.md) | Test the research premise · `plan`, `review`, `reassess` | `/validate-problem plan Design a study that takes two weeks and uses a fixed schedule as the baseline.` |
| [check-scope](skills/check-scope/SKILL.md) | Set the scope of a paper · `define`, `review`, `reduce`, `complete` | `/check-scope reduce Read the draft and identify optional experiments.` |
| [write-paper](skills/write-paper/SKILL.md) | Adapt the manuscript to the field and evidence · `outline`, `draft`, `review`, `revise`, `polish` | `/write-paper outline Compare how security and theory papers introduce similar results. Propose an outline for our manuscript.` |
| [make-fig](skills/make-fig/SKILL.md) | Plot with SciencePlots. Defaults to IEEE style and vector PDF. | `/make-fig Plot latency_ms against clients from results.csv as figures/latency.pdf` |

## Repository structure

```text
research-help/
    LICENSE
    README.md
    README.zh-TW.md
    check_consistency.py
    skills/
        find-problem/SKILL.md
        validate-problem/SKILL.md
        check-scope/SKILL.md
        write-paper/
            SKILL.md
            references/
                research-types.md
                narrative.md
                scientific-writing.md
        make-fig/SKILL.md
```

After editing shared sections, run `python3 check_consistency.py` from the repository root.

## Research project files

Ask the agent to save research records in your project when needed. You can specify plot names and paths.

For multiple questions, use separate sections in the same problem and validation files. IDs are unique across the project. Reuse IDs for questions (`Q1`), hypotheses (`H1`), claims (`C1`), evidence (`E1`) and sources (`S1`). Older records without IDs still work. Closing a validation leaves the research direction open unless the researcher also archives it.

For later sessions, ask the agent to save the argument and your decisions in `research/OUTLINE.md`, and the evidence for each claim and open requests in `research/SOURCES.md`. The agent checks existing notes against the current sources and only writes the files you request.

```text
research-project/
    research/
        PROBLEM.md
        VALIDATION.md
        OUTLINE.md
        SOURCES.md
    RESEARCH_SCOPE.md
    figures/
        latency.py
        latency.pdf
```

## Researcher and AI responsibilities

The agent can organize evidence, propose tests, flag gaps and help revise a manuscript. The researcher approves decisions and manages experiment execution, with AI tools if useful. Researchers handle peer review, rebuttals and submission checks themselves.
