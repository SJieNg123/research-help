---
name: check-scope
description: Define, review, reduce or complete a research scope contract. Use for a research scope contract, proposed extensions, minimum design and evidence, scope creep or readiness to write.
---

# Research scope contract

Define the smallest coherent contribution with enough evidence to support it. Keep the researcher's approved constraints visible.

Choose the requested operation. If omitted, infer it from context. Clarify material ambiguity. State the operation and run only that operation unless the researcher requests more.

## Check available sources first

Start with the request and supplied material. Search the current project for relevant records, including `research/PROBLEM.md`, `research/VALIDATION.md` and `RESEARCH_SCOPE.md`. If a record is missing or incomplete, look for equivalent evidence in proposals, notes, manuscripts, code, configurations, logs, results and recorded researcher decisions. Follow relevant references within the available sources. No particular file or prior skill invocation is required.

Check each source against the question, version, assumptions, workload and metrics. Cite the relevant path, section or source for each material conclusion. Distinguish observations, hypotheses, proposed actions and approved decisions. Report conflicting or inaccessible sources.

Complete all supported parts. For each unresolved item, write **Insufficient information**, state what is missing and which decision it prevents. Never assume a threshold, stage, approval or result. Leave an unsupported verdict open. Do not create missing upstream records or require the researcher to restate available facts.

Use the researcher's language. Keep decisions with the researcher. Do not assign numerical scores to research directions.

## Traceable decisions

IDs are unique across the project. Check existing and archived records before assigning an ID. Reuse the same ID for the same item across questions and files. Use IDs for questions (`Q1`), hypotheses (`H1`), claims (`C1`), evidence (`E1`) and publications (`S1`). Keep IDs for wording changes. Give a materially different item a fresh ID and link its predecessor. Never recycle retired IDs. For older records, use exact locations until a mapping is clear. No migration or file creation is required.

For each material judgment about prior work or novelty, cite the source and passage inspected. Label access as **Full text consulted**, **Partial text**, **Abstract only**, **Secondary source**, **Researcher supplied** or **Metadata only**. Identify abstract use even for supplied papers. Limit conclusions to what the passage establishes. Leave novelty unverified when coverage or access is insufficient.

## Scope and stage

Use the specified contract or `RESEARCH_SCOPE.md` at the project root. Keep contract status (DRAFT, APPROVED, CLOSED) separate from research stage. Only the researcher can approve, amend or close a contract.

Read the latest explicit researcher decision for the same question from `research/VALIDATION.md` or equivalent evidence, including legacy contracts. Cite the source. Treat the stage in a contract as a snapshot. Flag stale or conflicting records. Only `validate-problem` assesses stage transitions. Never promote or demote the project here.

* **EXPLORATORY** limits scope to the approved validation question, minimum setup, budget and stopping criteria. The approved validation plan for that question and version governs criteria, budget and stopping conditions. Cite the plan in `research/VALIDATION.md` or equivalent explicit approval if the file is missing. Sections 5 and 7 only reference those decisions. Flag a conflicting scope summary. If approvals conflict with no clear replacement, withhold affected judgments. Do not design a complete solution.
* **CONFIRMED** permits formal claim and evidence planning within the validated assumptions. If the motivation changes, flag the affected work for reassessment before recommending further investment.
* If stage evidence is missing or disputed, report the uncertainty. Still analyze claims, dependencies and evidence that do not require a stage decision. Withhold stage dependent conclusions.

For review and completion, look for an approved contract or equivalent explicit criteria. In EXPLORATORY, use the approved validation plan for the investigation even without a separate contract. If absent, provide a provisional analysis of the available material. Withhold any classification or final verdict that depends on missing scope or approval. Do not create a replacement contract.

## Principles

1. Start with the problem, not the preferred technique. Distinguish documented problems from plausible but untested assumptions.
2. Separate problem existence, severity, research gap, and solution necessity. A novel combination of techniques is not sufficient evidence of a meaningful gap.
3. Define one central research question and one primary claim. Allow supporting claims only when needed for the central argument.
4. Prefer the simplest adequate design. Every mechanism, proof, baseline, and experiment must have an explicit purpose.
5. Reduce scope by narrowing the claim, workload, assumptions, or problem boundary. Never remove evidence necessary to support a retained claim.
6. Treat unaddressed issues as limitations or future work unless they invalidate a claim or a stated guarantee.
7. Do not assume that conferences require less depth than journals. Use the target venue's current scope, submission rules, and relevant accepted papers when available.
8. Do not invent evidence, novelty, thresholds, or results. Mark unverified claims as hypotheses. Preserve the original threshold and verdict. Label a threshold informed by observed results as retrospective for those results. Propose it separately for any future test.
9. Put the contribution first. Separate what differs from prior work from what we can learn. A new method, dataset, application, or combination alone does not establish significance. An established method can reveal a limitation, a theoretical boundary, a design tradeoff, or a finding that changes practice.

## Cumulative scope changes

For `review`, `reduce` and `complete`, consult available contract history, including Git revisions and diffs when accessible. A commit alone cannot establish approval. Report approved, consumed and remaining amounts per resource with units, date and source. Derive balances only from comparable amounts. Mark missing usage or balances unknown. For exploratory budgets cite the plan and usage evidence without duplicating limits in the contract.

For `review` and `reduce`, compare the first approved contract for this question and stage, the current approved scope and the proposed scope. Include actual work beyond the contract. Distinguish approved amendments, unapproved additions and pending proposals. If the original contract is unavailable, identify the earliest reliable baseline and state what history is missing.

* Has the primary claim or validation question changed? Identify any independent questions added along the way.
* Which components, proof obligations, baselines and experiments have been added or removed in total? Count distinct obligations when possible. Do not count shared work twice.
* Does the remaining budget cover the combined outstanding work? Separate known costs from estimates and flag missing information.

Report the cumulative impact alongside the local recommendation. If the combined scope exceeds the budget, propose what to defer or which claim to narrow. Preserve evidence required for retained claims. Refer changes to the underlying premise to `validate-problem reassess`. Leave changes to the contract and stage to the researcher.

## Operations

### define

1. Summarize the research problem, relevant validation evidence and limits. Identify unresolved dependencies. Reuse discovery and validation work.
2. State one central question and primary claim or exploratory hypothesis. Explain the expected contribution and summarize the closest prior work. Flag unverified novelty.
3. Select the minimum design. Map each retained claim to necessary evidence and the simplest credible alternative. Keep proposed thresholds separate from approved criteria.
4. In EXPLORATORY, reference the approved plan for checks, limits and stopping rules. Flag missing approvals. In CONFIRMED, define exclusions, costs, budget and stopping conditions. Return a DRAFT using the contract format. For existing contracts propose amendments separately.

### review

Compare the proposed change with the approved contract and current research stage. Apply the deletion test: if this change is omitted, does the current claim remain meaningful, valid, and adequately supported under the stated assumptions? In exploratory scope, ask whether the change is necessary to resolve the validation decision.

When the evidence permits, use one classification.

- REQUIRED: omission invalidates the claim, guarantee, or essential evaluation.
- SUPPORTING: strengthens an existing claim or validation decision but is not automatically necessary. State the evidence gap it addresses.
- BACKLOG: useful enhancement or independent research question outside the current scope.
- REJECT: no justified benefit, unnecessary complexity, or unsupported premise.

Report the affected claim, reason, expected benefit, cost, and recommendation. If the change exposes a genuine correctness, security, or validity issue, flag it even if it increases scope. Do not silently change the contract or implement the extension. Request approval for material changes.

### reduce

1. Extract the central contribution and map current components and experiments to claims. In exploratory scope, map work to validation decisions instead.
2. Identify independent claims and optional extensions. Apply the deletion test to each.
3. Propose a focused version that preserves the strongest coherent contribution, with a clear boundary and all necessary evidence. If relevant, contrast it with the broader version.
4. Identify what to keep, defer, or remove, and why. Preserve necessary baselines, proofs, realistic evaluation, and reproducibility.
5. Explain the risks of the smaller scope. Do not assume that fewer pages, experiments, or contributions make a paper suitable for a conference. Do not split work into separate papers unless each has an independent, adequate contribution and publication overlap is addressed.
6. Request approval before changing the contract or project files.

### complete

In EXPLORATORY, report only whether the agreed investigation is complete, incomplete, stopped under an approved rule or impossible to determine. Cite the plan, work performed, missing checks and resource use. Hand the evidence to `validate-problem review` when finished or stopped. Leave all evidence verdicts and stage assessment to that review. Stop here.

In CONFIRMED, compare actual evidence with the approved contract and original criteria. For each claim ID, link evidence IDs and label support SUFFICIENT, INSUFFICIENT or CONTRADICTED. Check baselines, assumptions, correctness, limitations, reproducibility and evaluation validity. State what the findings establish, where they hold, what remains unknown and whether the original motivation holds. Preserve the original verdict and give one supported recommendation.

* **STOP AND WRITE** when all retained claims have sufficient evidence. Defer optional work.
* **CONTINUE** when specific evidence is missing. Identify the smallest necessary tasks within budget.
* **REASSESS** when the premise or central claim is undermined. Identify the failed assumption and refer it to `validate-problem reassess`.
* **CLOSE** when further effort is unjustified under the agreed objectives or constraints. Leave the closure decision to the researcher.

Report unexpected findings separately as candidates for future investigation. Do not automatically make them new contributions. Do not equate readiness to write with guaranteed publication or acceptance.

## Contract format

# Research Scope Contract

Status: DRAFT / APPROVED / CLOSED
Research stage: EXPLORATORY / CONFIRMED (cite the decision or mark missing)
Target venue or research objective: TBD

## 1. Research Problem
Affected system or users, current methods, failure conditions, evidence of severity. Reference problem discovery or validation records if available. Summarize relevant outcomes and remaining uncertainties.

## 2. Main Claim
One question ID and its text, linked hypothesis IDs and, when applicable, the primary and supporting claim IDs with their statements. In exploratory scope, state the motivation hypothesis instead of committing to a solution claim. Distinguish established findings from expected results.

## 3. Contribution and Novelty

### Expected Contribution

State what remains unknown, what the study could establish, and why that would matter. Identify whose understanding or decision could change. Link the expected contribution to the evidence in Section 5. Separate established findings from expectations.

### Core Novelty

Identify the closest prior work and the precise difference that enables the contribution. State how you verified the difference. Mark unverified novelty explicitly.

## 4. Minimum Design
Essential components, assumptions, and interfaces. Explain why each component is needed. Identify the simplest competing approach. In exploratory scope, specify only the minimum validation setup.

## 5. Required Evidence
**EXPLORATORY** Cite only the approved plan version and the exact locations of the relevant checks.

**CONFIRMED** Map claim IDs to evidence IDs, required experiments, baselines, metrics, proofs and decision criteria. Record criteria before results are available. Include practical improvement where relevant. For each budget item record approved, consumed and remaining amounts, unit, date and source or unknown.

## 6. Out of Scope
Explicit exclusions, limitations, and research backlog. State why each exclusion does not invalidate retained claims.

## 7. Stopping Criteria
**EXPLORATORY** Cite the approved plan version and stopping rule locations only.

**CONFIRMED** State when to write, continue targeted work, reassess or close. Identify unresolved decisions and blockers.

## Optional change history

When asked to record a change, append it to the same contract. Include the date, original contract reference, change and reason, affected claim, evidence and budget impact, and researcher decision. Preserve the original version. Keep proposals separate from approved amendments.

## Operating boundaries

Keep responses concise and specific. Do not add features, experiments, security mechanisms, or theoretical results solely to increase perceived novelty or paper size. Do not change an approved contract, manuscript, code, experiment configuration, or results unless the researcher authorizes that action. If asked to save the contract, use RESEARCH_SCOPE.md in the specified project unless another path is requested. Preserve the approved version and record material changes and their reasons. When evidence is unavailable, state the limitation. This skill provides research planning and critique, not peer review certification.

Start each response with the following fields.

- Operation
- Research stage
- Contract status
- Decision or recommendation
- Main reason

Provide supporting analysis only as needed.
