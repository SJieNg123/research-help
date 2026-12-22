# Research Help

English | [繁體中文](README.zh-TW.md)

Use these skills to formulate a research question, test its assumptions, set its scope, write a paper and plot results.

## Overall architecture

```mermaid
flowchart TD
    A[Research interest] --> B[find-problem]
    B --> C[PROBLEM.md]
    C --> D[validate-problem]
    D --> E[VALIDATION.md]
    E --> F{Recommendation}
    F -->|Continue validation| D
    F -->|Reformulate| B
    F -->|Close| H[Archive]
    F -->|Proceed| G{Researcher approves?}
    G -->|Pending| W[Keep current stage]
    G -->|Yes| I[check-scope define]
    I --> J[RESEARCH_SCOPE.md]
    J -->|Scope approved| K[Research execution]
    K --> L[check-scope complete]
    L -->|Continue| K
    L -->|Reassess| D
    L -->|Close| H
    L -->|Stop and write| M[write-paper]
```

Start at any step. All records are optional. If a file is missing, the agent first searches available drafts, code, results and decisions. It completes supported work and flags missing or conflicting evidence.

Only `validate-problem` assesses transitions between `EXPLORATORY` and `CONFIRMED`. The researcher approves stage changes, selects directions and decides when to close a project. Approving a validation plan does not confirm the premise.

## Usage

Load the relevant skill folder in your agent. If it supports slash commands, use the examples below. Otherwise, ask it to read the linked `SKILL.md` and give the same operation and context.

| Skill | Purpose and operations | Example |
| --- | --- | --- |
| [find-problem](skills/find-problem/SKILL.md) | Identify the knowledge gap · `explore`, `formulate`, `critique`, `compare` | `/find-problem explore When does a fixed aggregation schedule fail?` |
| [validate-problem](skills/validate-problem/SKILL.md) | Test the research premise · `plan`, `review`, `reassess` | `/validate-problem plan Design a study that takes two weeks and uses a fixed schedule as the baseline.` |
| [check-scope](skills/check-scope/SKILL.md) | Set the scope of a paper · `define`, `review`, `reduce`, `complete` | `/check-scope reduce Read the draft and identify optional experiments.` |
| [write-paper](skills/write-paper/SKILL.md) | Adapt the manuscript to the field and evidence · `outline`, `draft`, `review`, `revise`, `polish` | `/write-paper outline Compare how security and theory papers introduce similar results. Propose an outline for our manuscript.` |
| [make-fig](skills/make-fig/SKILL.md) | Plot with SciencePlots. Defaults to IEEE style and vector PDF. | `/make-fig Plot latency_ms against clients from results.csv as figures/latency.pdf` |

`write-paper` first examines how comparable papers present their findings. Every operation gives a separate source record with exact locations, identifies claims based only on abstracts and requests a PDF or excerpt when full text is needed.

During a review, `write-paper` checks whether results can be compared, whether sections agree and what the study adds to prior work. For example, it flags a claim about total service latency if the figure measures inference alone. During revision and polishing, it preserves scientific meaning and earlier corrections. It presents any proposed change in meaning for your approval.

## Repository structure

```text
research-help/
    LICENSE
    README.md
    README.zh-TW.md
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

## Research project files

Ask the agent to save research records in your project when needed. You can specify plot names and paths.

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
