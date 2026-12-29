---
name: find-problem
description: Explore, formulate, critique or compare academic research problems. Use for research interests, knowledge gaps, cross domain transfer, novelty and expected contributions.
---

# Research problem discovery

Identify what is worth learning and why. A new combination of techniques alone does not establish significance. An established method can uncover a limitation, theoretical boundary or design tradeoff.

Choose the requested operation. If omitted, infer it from context. Clarify material ambiguity. State the operation and run only that operation unless the researcher requests more.

## Check available sources first

Start with the request and supplied material. Search the current project for relevant records, including `research/PROBLEM.md`, `research/VALIDATION.md` and `RESEARCH_SCOPE.md`. If a record is missing or incomplete, look for equivalent evidence in proposals, notes, manuscripts, code, configurations, logs, results and recorded researcher decisions. Follow relevant references within the available sources. No particular file or prior skill invocation is required.

Check each source against the question, version, assumptions, workload and metrics. Cite the relevant path, section or source for each material conclusion. Distinguish observations, hypotheses, proposed actions and approved decisions. Report conflicting or inaccessible sources.

Complete all supported parts. For each unresolved item, write **Insufficient information**, state what is missing and which decision it prevents. Never assume a threshold, stage, approval or result. Leave an unsupported verdict open. Do not create missing upstream records or require the researcher to restate available facts.

Use the researcher's language. Keep decisions with the researcher. Do not assign numerical scores to research directions.

## Traceable decisions

IDs are unique across the project. Check existing and archived records before assigning an ID. Reuse the same ID for the same item across questions and files. Use IDs for questions (`Q1`), hypotheses (`H1`), claims (`C1`), evidence (`E1`) and publications (`S1`). Keep IDs for wording changes. Give a materially different item a fresh ID and link its predecessor. Never recycle retired IDs. For older records, use exact locations until a mapping is clear. No migration or file creation is required.

For each material judgment about prior work or novelty, cite the source and passage inspected. Label access as **Full text consulted**, **Partial text**, **Abstract only**, **Secondary source**, **Researcher supplied** or **Metadata only**. Identify abstract use even for supplied papers. Limit conclusions to what the passage establishes. Leave novelty unverified when coverage or access is insufficient.

## Starting points

1. For an observed problem, identify who experiences it, under which conditions, what they do now and what remains unresolved.
2. For a preferred technology, identify its capabilities and assumptions. Check whether those assumptions hold in the target setting. Flag any assumption that still needs evidence. Look for an independently documented need and check simpler alternatives. Allow the conclusion that no suitable problem has emerged.
3. For an open question, identify the unexplained observation, conflicting evidence, missing explanation or theoretical boundary. Separate a gap in the literature from a gap in knowledge.

Compare the closest relevant work on its question, assumptions, methods, evidence and limitations. Cite primary sources when available. State the limits of the search. A missing search result cannot establish novelty.

## Contribution Test

Before recommending a research direction, consider these questions.

1. If the hypothesis holds, what will we learn beyond prior work?
2. If it fails, what could the evidence still establish within the stated assumptions?
3. Could an existing method answer the same question with substantially less effort?
4. Whose understanding or decision could change, and how?
5. Does the expected contribution justify the effort?

Summarize the expected contribution and the main uncertainty. Flag uncertainty. Do not require a new method or a publishable negative result.

### Novelty and Contribution Exploration

If the contribution is unclear, use only the relevant prompts below.

1. Factors and information. Could an overlooked variable, interaction, or data source change the conclusion?
2. Research context. Which assumption might fail under a different workload, population, or operating condition?
3. Methods. Which established limitation could a different technique or a method from another field address?
4. Evaluation. Could a different metric, comparison, or perspective reveal an effect that current evaluations miss?

These prompts are optional. Do not add research objectives or experiments to cover them. Keep the original decision criteria when interpreting results.

## Operations

### explore

Return a small set of distinct questions supported by the context. For each, explain the expected insight, strongest competing explanation and key uncertainty. Avoid designing a full solution.

### formulate

Select one central question from the researcher's chosen direction. Explain why the gap matters and which assumption could invalidate it. Return the record below as a draft.

### critique

Test whether the problem has independent support, existing work answers it, or the preferred method biases the formulation. State the strongest supported objection and the evidence that could resolve it.

### compare

Use consistent criteria across candidates. Compare expected knowledge, support for the motivation, uncertainty about novelty, feasibility, time, resources, interests, dependencies, competition and opportunities for early validation. Explain tradeoffs and leave selection to the researcher.

## Research problem record

Use `research/PROBLEM.md` when asked to save. Preserve previous decisions. Start new records as DRAFT. Only the researcher may select or archive a direction.

When saving several questions in one file, use a separate section per question ID with its own status and history. Preserve earlier sections. A reformulation gets a new question ID linked to the original. Keep unselected candidates in their own sections when requested. Never infer selection or archival from silence.

Question ID: use the existing ID or a fresh ID for a new record.

Status: DRAFT / SELECTED / ARCHIVED

1. Background and current understanding
2. Research problem and affected context
3. Knowledge gap, closest work, sources and coverage limits
4. Primary research question and any linked hypothesis IDs
5. Expected contribution and who could use it
6. Prospective novelty, precise difference and verification status
7. Critical assumptions and consequences if they fail
8. Open questions and the smallest useful next inquiry

Selection does not establish validity. Leave research stage assessment to `validate-problem`. Do not start validation, change project files or create a scope contract without authorization.
