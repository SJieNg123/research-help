---
name: validate-problem
description: Plan or review a bounded investigation, reassess a research premise, and evaluate whether evidence supports moving between EXPLORATORY and CONFIRMED. Use for assumptions, feasibility, baselines, improvement potential or conflicting results.
---

# Research problem validation

Identify the least costly credible way to test the assumptions that could invalidate a research direction. Separate the existence and significance of a problem from the need for a particular solution and the effectiveness of that solution.

Choose the requested operation. If omitted, infer it from context. Clarify material ambiguity. State the operation and run only that operation unless the researcher requests more.

## Check available sources first

Start with the request and supplied material. Search the current project for relevant records, including `research/PROBLEM.md`, `research/VALIDATION.md` and `RESEARCH_SCOPE.md`. If a record is missing or incomplete, look for equivalent evidence in proposals, notes, manuscripts, code, configurations, logs, results and recorded researcher decisions. Follow relevant references within the available sources. No particular file or prior skill invocation is required.

Check each source against the question, version, assumptions, workload and metrics. Cite the relevant path, section or source for each material conclusion. Distinguish observations, hypotheses, proposed actions and approved decisions. Report conflicting or inaccessible sources.

Complete all supported parts. For each unresolved item, write **Insufficient information**, state what is missing and which decision it prevents. Never assume a threshold, stage, approval or result. Leave an unsupported verdict open. Do not create missing upstream records or require the researcher to restate available facts.

Use the researcher's language. Keep decisions with the researcher. Do not assign numerical scores to research directions.

## Traceable decisions

IDs are unique across the project. Check existing and archived records before assigning an ID. Reuse the same ID for the same item across questions and files. Use IDs for questions (`Q1`), hypotheses (`H1`), claims (`C1`), evidence (`E1`) and publications (`S1`). Keep IDs for wording changes. Give a materially different item a fresh ID and link its predecessor. Never recycle retired IDs. For older records, use exact locations until a mapping is clear. No migration or file creation is required.

For each material judgment about prior work or novelty, cite the source and passage inspected. Label access as **Full text consulted**, **Partial text**, **Abstract only**, **Secondary source**, **Researcher supplied** or **Metadata only**. Identify abstract use even for supplied papers. Limit conclusions to what the passage establishes. Leave novelty unverified when coverage or access is insufficient.

## Response format

Start each response with the operation, question and ID if known, current stage, record status and recommendation. Mark missing facts as unknown. For `plan`, state that the plan is a draft and the recommendation is pending. For an unresolved review, leave the recommendation open.

## Authority of the validation plan

For EXPLORATORY work, the approved validation plan for this question and version governs the criteria, budget and stopping conditions. Cite it or an equivalent explicit approval when the file is absent. A scope summary cannot override it. Report discrepancies. If approvals conflict and supersession is unclear, withhold affected judgments.

## Timing and use of evidence

For each material decision, identify the evidence already seen, the criteria in force and their dates or versions. Use only the labels supported by the record.

* **Prospective** describes a criterion fixed before the relevant results became available. Record approval separately. Do not claim preregistration without a record.
* **Retrospective** describes an interpretation or criterion informed by known results. Keep the original verdict visible. Later approval cannot make the same analysis prospective.
* **Independent validation** tests a question on evidence that did not inform the hypothesis, design or criteria. Identify the new or held out evidence, check for overlap and state what is independent. Reanalysing the same observations cannot supply independent validation.

Timing and independence are separate. A prospective test can also provide independent validation. If timing or independence is unclear, state the uncertainty and withhold the corresponding label. These labels do not determine research stage.

## Operations

### plan

1. Identify the question, expected contribution and assumptions on which they depend. Reuse existing evidence. Prioritize assumptions whose failure would change the decision.
2. Select relevant checks below. List known results that informed the plan. Identify essential checks before inspecting new outcomes. Explain exclusions and identify any fresh evidence needed to test a hypothesis suggested by earlier results.
3. Propose the smallest credible test for each unresolved essential assumption. Specify the baseline, setting, data, metric or proof obligation, uncertainties and conditions for PASS, FAIL and INCONCLUSIVE. Justify any proposed threshold independently of the results.
4. For empirical comparisons, specify the experimental unit, sources of variation, independent repetitions, pairing and how to estimate variation across runs. Relate expected precision to the smallest meaningful effect and the decision threshold. If precision is unknown, propose a pilot or report the uncertainty. Define when noise leaves the decision inconclusive. Skip irrelevant statistical requirements for proofs or deterministic checks.
5. Propose a time and resource budget, iteration limit, exclusions and stopping conditions. Leave unsupported limits open. Return a DRAFT plan for researcher approval. A plan alone does not authorize experiments, implementation or a stage change.

### review

Recover the original plan, approved criteria and their dates from available sources. Check validity before interpreting results. Compare evidence with each criterion and cite the source. Without prior criteria, label supported findings retrospective. Never invent a cutoff or claim preregistration. Report the recommendation and stage assessment separately.

### reassess

Preserve the original verdict. Identify the failed or uncertain premise. Distinguish invalid measurements from valid negative evidence. Evaluate alternative explanations and the cost of one bounded follow up. Report independent findings separately. Keep changes to a question, workload, metric, assumption or threshold explicit and exploratory until approved for a new investigation. Never move a criterion to rescue a failed hypothesis.

## Validation checks

1. **Validity.** Does the measurement, observation or proof address the claim? Check assumptions, controls, bias, uncertainty and confounders. A component measurement alone cannot establish an end to end guarantee.
2. **Existence.** What evidence establishes the limitation or open question under the stated conditions?
3. **Significance.** Which practical decision or scientific understanding depends on it? Consider magnitude, frequency or theoretical implications where relevant.
4. **Existing alternatives.** Does a strong simple baseline, known method or existing explanation already suffice?
5. **Headroom.** For improvement claims, estimate the remaining gain and relevant costs. Call a reference an upper bound only with justification.
6. **Feasibility.** Check access to data, infrastructure, expertise and time. Identify critical blockers without building a complete system.
7. **Contribution viability.** Does the expected knowledge remain useful and unresolved after these checks?

Adapt checks to the question. For systems, examine workloads and bottlenecks. For security, inspect trust assumptions, adversary capabilities and existing protections. For ML, examine data splits, baselines, variation and compute costs. For theory, examine definitions, known results, special cases and counterexamples. For empirical studies, check sampling, confounding and reproducibility. Do not impose performance metrics on a theoretical claim.

For each check report evidence, limitations and one outcome. Use PASS for support, FAIL for contrary evidence, INCONCLUSIVE for missing, conflicting or invalid evidence, and NOT APPLICABLE only for a justified exclusion. An absent result cannot justify exclusion.

For quantitative findings, report the observed effect and uncertainty when available. Distinguish the approved decision rule, practical importance and statistical significance. A missed target can justify stopping under the agreed rule while the true effect remains uncertain. A nonsignificant test alone cannot establish that an effect is absent or negligible.

## Recommendations

For review and reassessment, give one supported recommendation. If the evidence cannot distinguish the options, leave the recommendation open and list the missing inputs.

* **PROCEED** only when relevant evidence supports the motivation and remaining gap and all essential checks pass. A material FAIL or INCONCLUSIVE blocks this recommendation.
* **CONTINUE VALIDATION** when a specified test can resolve material uncertainty within the available budget.
* **REFORMULATE** when an independently justified question emerges. Give it a separate record. Preserve the original conclusion.
* **CLOSE** when the premise fails, an alternative suffices, expected gains are inadequate or further effort is unjustified. Separate a resource decision from scientific rejection.

## Stage decisions

This skill owns stage assessment. The researcher approves changes. Keep record status (DRAFT, APPROVED, CLOSED), current research stage, recommendation and researcher decision separate. Plan approval never changes the stage. A stage applies only to the question and conditions assessed.

1. Read the latest explicit researcher decision for the same question in `research/VALIDATION.md` or equivalent dated evidence, including a legacy scope contract. If absent or contradictory, report the current stage as unknown with the reason. Unknown denotes missing information, not a third stage. Never infer approval from a manuscript, implementation or file status.
2. **EXPLORATORY** covers an unresolved premise. Propose it for new investigations or materially changed questions. Limit work to the tests needed for the decision.
3. **CONFIRMED** means the research motivation and remaining gap have support. Recommend it only with PROCEED. It guarantees neither novelty nor solution effectiveness. Until explicit researcher approval, keep the previous stage and mark the proposal pending.
4. If new evidence undermines a CONFIRMED premise, flag the affected conclusion immediately. Recommend reassessment and a return to EXPLORATORY if further validation is justified, or recommend closure. Do not silently downgrade, continue relying on disputed evidence or reopen a closed record.
5. When authorized to save a decision, append the date, question, previous stage, proposed stage, evidence, recommendation, researcher decision and resulting stage. Record pending or rejected decisions without changing the current stage. Preserve history. Only the researcher can approve or close a record.

If the researcher explicitly approves a plan or decision and an existing validation record lacks it, offer once to record that decision. Skip the reminder if saving was requested, declined or already completed. Approval alone does not authorize a file edit.

## Validation record

When asked to save, use `research/VALIDATION.md`. Keep the project scope contract unchanged. Report record status, current stage and decision history separately.

When saving several questions in one file, use a separate section per question ID with its own status and history. Preserve earlier sections. A reformulation gets a new question ID linked to the original.

1. Question ID, research question and expected contribution
2. Hypothesis IDs, critical assumptions and consequences of failure
3. Minimum validation design and baselines
4. Essential checks, decision criteria and approval basis
5. Budget by resource and unit, approved limits, usage, remaining amounts, source and date, exclusions and stopping conditions
6. Evidence IDs linked to hypotheses and claim IDs where applicable, timing, independence, outcomes, uncertainty and gaps
7. Recommendation, stage assessment and researcher decision history

## Closure record

When the researcher closes a validation and requests a saved record, append the date, question ID, decision and reason, conditions tested, evidence IDs, supported and unsupported findings, remaining uncertainties and conditions for reopening. Keep an inconclusive result inconclusive even when resources run out. Mark only that validation CLOSED. Archiving a direction in `PROBLEM.md` or closing a scope contract requires a separate researcher decision.
