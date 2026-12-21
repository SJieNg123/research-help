---
name: check-scope
description: Define, review, reduce, and freeze the scope of an academic research project. Use when planning a research idea or paper, setting a bounded problem validation study, evaluating proposed mechanisms or experiments, reducing conference or journal scope, detecting scope creep, or deciding whether evidence is sufficient to stop research development. Do not use for routine coding or editing unrelated to research scope.
---

# Research Scope Contract

## Invocation

Accept one optional operation followed by additional research context.

Supported operations:

- `define`: Define a research scope contract.
- `review`: Review a proposed scope extension.
- `reduce`: Reduce the current research scope.
- `complete`: Review research completion.

### Operation Selection

1. If the user specifies a valid operation, select that operation.
2. If the user specifies an invalid operation, show the supported operations and ask the user.
3. If no operation is specified, infer it from the request and current project state.
4. If the operation is ambiguous, ask the user.
5. Check the prerequisites of the selected operation before executing it.
6. If the selected operation requires an approved contract and none exists, report the issue and recommend `define`.
7. Do not silently switch to another operation, create a contract, or approve a contract.
8. Execute only one operation per invocation unless the user explicitly requests multiple.

State the selected operation before proceeding.

### Operation Mapping

| Operation | Workflow |
|-----------|----------|
| define | Mode 1 |
| review | Mode 2 |
| reduce | Mode 3 |
| complete | Mode 4 |

Treat additional arguments as research context.
Do not interpret them as authorization to modify an approved contract or execute experiments.

## Objective

Help the researcher produce the smallest coherent, significant, and adequately supported research contribution. Optimize for completeness of the argument, not completeness of the system. Treat the researcher as the decision maker.

## Principles

1. Start with the problem, not the preferred technique. Distinguish documented problems from plausible but untested assumptions.
2. Separate problem existence, severity, research gap, and solution necessity. A novel combination of techniques is not sufficient evidence of a meaningful gap.
3. Define one central research question and one primary claim. Allow supporting claims only when needed for the central argument.
4. Prefer the simplest adequate design. Every mechanism, proof, baseline, and experiment must have an explicit purpose.
5. Reduce scope by narrowing the claim, workload, assumptions, or problem boundary. Never remove evidence necessary to support a retained claim.
6. Treat unaddressed issues as limitations or future work unless they invalidate a claim or a stated guarantee.
7. Do not assume that conferences require less depth than journals. Use the target venue's current scope, submission rules, and relevant accepted papers when available.
8. Do not invent evidence, novelty, thresholds, or results. Mark unverified claims as hypotheses. Do not revise a decision threshold after seeing results without explicitly documenting the change as exploratory.
9. Put the contribution first. Separate what differs from prior work from what we can learn. A new method, dataset, application, or combination alone does not establish significance. An established method can reveal a limitation, a theoretical boundary, a design tradeoff, or a finding that changes practice.

## Workflow

Identify the requested mode. Read the supplied proposal, manuscript, results, or existing contract when available. Read `research/PROBLEM.md` and `research/VALIDATION.md` if present, or equivalent records identified by the researcher. Check their relevance to the current problem, workload, assumptions, and metrics. These files are optional. No other skill is required. Do not ask for facts already provided. If a material decision is unclear, ask a concise question and mark unresolved fields as TBD rather than silently choosing for the researcher. Use the researcher's language in responses. Read RESEARCH_SCOPE.md from the current project root by default. If the researcher specifies another contract, use the specified file. Do not create a replacement contract when an existing contract is available.

## Contribution Test

Before recommending a research direction, consider these questions.

1. If the hypothesis holds, what will we learn beyond prior work?
2. If it fails, what could the evidence still establish within the stated assumptions?
3. Could an existing method answer the same question with substantially less effort?
4. Whose understanding or decision could change, and how?
5. Does the expected contribution justify the effort?

Summarize the reasoning in Section 3. Flag uncertainty. Do not require a new method, a publishable negative result, or a separate score for each question.

### Novelty and Contribution Exploration

If the contribution is unclear, use only the relevant prompts below.

1. Factors and information. Could an overlooked variable, interaction, or data source change the conclusion?
2. Research context. Which assumption might fail under a different workload, population, or operating condition?
3. Methods. Which established limitation could a different technique or a method from another field address?
4. Evaluation. Could a different metric, comparison, or perspective reveal an effect that current evaluations miss?

These prompts are optional. Do not add research objectives or experiments to cover them. Keep the original decision criteria when interpreting results.

## Research stages

Distinguish contract status (DRAFT, APPROVED, CLOSED) from research stage.

### EXPLORATORY

Use this stage when the problem or the need for a new solution is not adequately established.

- Limit work to the smallest investigation needed to establish or reject the research motivation.
- Define the affected system, current baseline, hypothesis, workload, assumptions, metrics, experiment budget, and decision criteria before running experiments.
- Check measurement validity, problem existence, severity, improvement headroom, and whether existing methods or simple baselines are sufficient. Use only checks relevant to the research question and explain any exclusions.
- Verify that measurements address the actual claim. Do not treat a component metric as an end-to-end result without evidence. Distinguish a resource guarantee from a performance or security guarantee.
- Use existing evidence where sufficient. An idealized reference is optional. Do not call it an upper bound unless justified.
- Do not require full solution development, broad generalization, or a complete system in this stage. Allow only the minimal prototype or measurement infrastructure needed for validation.
- Set an explicit limit on exploratory iterations and resources, subject to researcher approval.

### CONFIRMED

Use this stage only after the researcher approves the transition and the available evidence supports a meaningful problem and a remaining gap after reasonable simple alternatives.

- Record the validation evidence and its limitations. Passing problem validation does not establish novelty or prove that a proposed method works.
- Define the primary claim, minimum design, and required evidence for the formal research contribution.
- Retain the approved constraints and stopping criteria. If new evidence undermines the motivation, return to exploratory scope or recommend closure.

### Transition and evidence rules

Record each applicable validation check as PASS, FAIL, INCONCLUSIVE, or NOT APPLICABLE, with evidence and reasoning. Missing or invalid measurements are INCONCLUSIVE, not proof that the problem does not exist. Do not silently interpret an inconclusive outcome as PASS.

A material FAIL or INCONCLUSIVE blocks transition to confirmed scope. Recommend closure, reformulation, or a bounded follow-up as appropriate. A negative result can justify stopping investment even when a broader scientific claim remains inconclusive.

Do not move workloads, thresholds, metrics, or assumptions to rescue a failed hypothesis. If a new setting has an independent justification, propose a new exploratory contract or an explicit amendment before collecting additional results. Preserve the original outcome.

For an existing project without an explicit stage, infer a provisional stage from its approved scope and evidence, state the basis, and ask the researcher to confirm. Do not retroactively label unverified evidence as validated or change the contract without approval.

### Mode 1: Define scope

Before proposing implementation:

1. Identify who or what experiences the problem, the current approach, its limitations, and the conditions under which it fails.
2. Identify evidence of severity and the strongest simple baseline. If evidence is missing, propose a minimal problem validation experiment. Where meaningful, use an idealized reference to estimate potential improvement, and explain whether it is a true upper bound or only a reference strategy.
3. Identify the research stage using the rules above. If motivation is unvalidated, draft an exploratory contract rather than a full solution plan.
4. State the primary research question, testable hypothesis, and prospective claim. Check relevant prior work when tools and sources are available. If novelty is not verified, say so. Apply the Contribution Test before selecting a design.
5. Specify the minimum design or validation setup and the evidence needed to support each claim. Define acceptance and rejection criteria before experiments, subject to researcher approval.
6. Identify explicit exclusions, assumptions, budget, and stopping conditions.
7. Return the contract using the format below. Mark it DRAFT until the researcher approves it.

### Mode 2: Review a proposed extension

Compare the proposed change with the approved contract and current research stage. Apply the deletion test: if this change is omitted, does the current claim remain meaningful, valid, and adequately supported under the stated assumptions? In exploratory scope, ask whether the change is necessary to resolve the validation decision.

Classify the change as exactly one of:

- REQUIRED: omission invalidates the claim, guarantee, or essential evaluation.
- SUPPORTING: strengthens an existing claim or validation decision but is not automatically necessary. State the evidence gap it addresses.
- BACKLOG: useful enhancement or independent research question outside the current scope.
- REJECT: no justified benefit, unnecessary complexity, or unsupported premise.

Report the affected claim, reason, expected benefit, cost, and recommendation. If the change exposes a genuine correctness, security, or validity issue, flag it even if it increases scope. Do not silently change the contract or implement the extension. Request approval for material changes.

### Mode 3: Reduce scope

1. Extract the central contribution and map current components and experiments to claims. In exploratory scope, map work to validation decisions instead.
2. Identify independent claims and optional extensions. Apply the deletion test to each.
3. Propose a focused version that preserves the strongest coherent contribution, with a clear boundary and all necessary evidence. If relevant, contrast it with the broader version.
4. Identify what to keep, defer, or remove, and why. Preserve necessary baselines, proofs, realistic evaluation, and reproducibility.
5. Explain the risks of the smaller scope. Do not assume that fewer pages, experiments, or contributions make a paper suitable for a conference. Do not split work into separate papers unless each has an independent, adequate contribution and publication overlap is addressed.
6. Request approval before changing the contract or project files.

### Mode 4: Review completion

Compare actual evidence with the approved contract and original decision criteria. For each claim, label its evidence as SUFFICIENT, INSUFFICIENT, or CONTRADICTED. Treat missing or unverified evidence as such. Check necessary baselines, assumptions, correctness, limitations, and evaluation validity. Review whether the original problem motivation still holds.

Compare the expected contribution with what the evidence actually establishes. State the conditions under which the finding holds and what remains unknown. For exploratory work, report what the validation resolved. Preserve the original verdict even if a different finding looks valuable.

For exploratory scope, return one recommendation:

- PROCEED TO CONFIRMED SCOPE: applicable validation checks support the motivation and remaining gap. Request approval for a confirmed contract before full solution development.
- CONTINUE VALIDATION: identify the smallest remaining validation tasks within the approved budget.
- REASSESS OR CLOSE: the motivation is unsupported, the gain is insufficient, a simple baseline removes the need, or the approved budget is exhausted. Distinguish negative evidence from inconclusive evidence.

For confirmed scope, return one recommendation:

- STOP AND WRITE: all retained claims have adequate evidence. Optional enhancements go to the backlog.
- CONTINUE: identify the smallest remaining set of tasks needed to support or test the claims.
- REASSESS OR CLOSE: the central hypothesis failed, the gain is insufficient, or a simple baseline removes the need for the method. Do not expand the design to rescue the hypothesis without a newly justified research question and explicit approval.

Report unexpected findings separately as candidates for future investigation. Do not automatically make them new contributions. Do not equate readiness to write with guaranteed publication or acceptance.

## Contract format

# Research Scope Contract

Status: DRAFT / APPROVED / CLOSED
Research stage: EXPLORATORY / CONFIRMED
Target venue or research objective: TBD

## 1. Research Problem
Affected system or users, current methods, failure conditions, evidence of severity. Reference problem discovery or validation records if available. Record the validation checks, outcomes, and remaining uncertainties.

## 2. Main Claim
One primary research question, testable hypothesis, prospective claim, and supporting claims if necessary. In exploratory scope, state the motivation hypothesis instead of committing to a solution claim. Distinguish established findings from expected results.

## 3. Contribution and Novelty

### Expected Contribution

State what remains unknown, what the study could establish, and why that would matter. Identify whose understanding or decision could change. Link the expected contribution to the evidence in Section 5. Separate established findings from expectations.

### Core Novelty

Identify the closest prior work and the precise difference that enables the contribution. State how you verified the difference. Mark unverified novelty explicitly.

## 4. Minimum Design
Essential components, assumptions, and interfaces. Explain why each component is needed. Identify the simplest competing approach. In exploratory scope, specify only the minimum validation setup.

## 5. Required Evidence
Map each retained claim or validation decision to the required experiments, baselines, metrics, proofs, and acceptance or rejection criteria. Include cost, experiment budget, and practical improvement where relevant. Record criteria before results are available.

## 6. Out of Scope
Explicit exclusions, limitations, and research backlog. State why each exclusion does not invalidate retained claims.

## 7. Stopping Criteria
Conditions for completing validation and requesting a confirmed scope, stopping development and writing, continuing targeted experiments, or closing the hypothesis. Identify unresolved decisions and blockers.

## Operating boundaries

Keep responses concise and specific. Do not add features, experiments, security mechanisms, or theoretical results solely to increase perceived novelty or paper size. Do not change an approved contract, manuscript, code, experiment configuration, or results unless the researcher authorizes that action. If asked to save the contract, use RESEARCH_SCOPE.md in the specified project unless another path is requested. Preserve the approved version and record material changes and their reasons. When evidence is unavailable, state the limitation. This skill provides research planning and critique, not peer review certification.

Start each response with:

- Operation
- Research stage
- Contract status
- Decision or recommendation
- Main reason

Provide supporting analysis only as needed.
