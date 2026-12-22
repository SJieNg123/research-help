---
name: write-paper
description: Plan, draft, review, revise or polish a scientific manuscript. Examine how comparable papers present their contributions and adapt the argument to the field, audience and evidence. Trace each passage to its sources, check comparisons and consistency, and preserve scientific meaning during revisions.
---

# Scientific writing

## Purpose

Help a reader understand what the study establishes, why it matters and where the result applies. Preserve the author's meaning and the strength of the evidence.

## Invocation

Accept `/write-paper [operation] [section or file] [context]`. Use an explicit operation when given. Otherwise infer it only when the intended action is clear. If the choice would change the author's claims or authorize an edit, clarify it first.

Use the manuscript language for manuscript text. Discuss decisions in the researcher's language. Return proposed text unless the researcher requests file edits. Do not run experiments, change research scope or approve a research stage.

## Before writing

1. Read the supplied text and find the relevant project sources. Look for a manuscript, results, proofs, figures, author notes and any scope or validation records. No specific file is required. Identify the manuscript version the researcher wants to edit. Check which results and proofs belong to it. Keep conflicting versions separate. Distinguish planned work from completed work.
2. Identify the field, intended readers, paper type, target venue if supplied and the contribution the evidence supports. Read `references/research-types.md`. Check how comparable papers guide readers to a result before choosing a structure or editing prose. Reuse a relevant previous assessment when the field, audience and contribution have not changed.
3. State the proposed central message in one sentence. Compare it with what the manuscript says. If they conflict, report the discrepancy before changing the main claim. When the evidence is incomplete, keep the claim provisional.
4. Apply the requested operation only. Do not turn a local edit into a full rewrite. If a missing source prevents a judgment, mark that item **Insufficient information**, explain the consequence and continue with the supported work.

## Optional project records

Read relevant entries in `research/OUTLINE.md` and `research/SOURCES.md` when they exist. Use the records to locate evidence and previous decisions. Confirm that the manuscript, audience, source version and claim still match before reusing a judgment. A saved note alone cannot verify a claim.

If a result, claim, assumption, source version or locator changes, recheck only the affected entries and linked passages. Mark unresolved support **Needs recheck** in the response. Preserve earlier researcher decisions and flag any conflict for the researcher. Never infer approval from a draft.

Create or update only the records explicitly requested. Use stable claim and source IDs across sessions. Keep detailed source mappings in `SOURCES.md` when both files are requested. If only the outline is requested, include the relevant source rows and open requests with it. If neither file is requested, return the notes in the response only.

Use these minimal layouts when useful. Omit empty items.

### `research/OUTLINE.md`

* Manuscript version, audience and venue if known.
* Central message, closest work, remaining question and contribution.
* Narrative choice, rationale and example paper IDs with locations.
* Section, reader question, claim ID, evidence ID, visual or appendix placement.
* Terms, notation, researcher decisions with dates or message references, and open issues. Keep proposed choices distinct from approved decisions.

### `research/SOURCES.md`

* Source ID, title or path, version, DOI or URL when known.
* Claim ID, manuscript location, source ID, exact passage or run, access level, support and qualifiers. Separate direct evidence, author interpretation and editorial judgment.
* Open item, affected claim IDs, missing material, question, status and last check. Retain unresolved citations. Combine requests for the same document. Record what resolves each request.

For example, an outline entry can read “C1. Results, paragraph 2. What is the inference latency? Use R4. The total service latency remains open.” Its hypothetical source entry can read “R4. Run 4, timing table, inference row, p99 column. Researcher supplied. Supports C1 for inference only.” The actual record must include the real file and version when available.

## Source record for every operation

Return the requested work and a separate **Source record** in the same response. Keep normal scholarly citations in the manuscript. Keep access notes, editing comments and requests for documents outside the manuscript. Never omit the record for a short edit.

1. Assign a stable location to each output unit. Use the section and paragraph, sentence, outline item, caption, table row or review finding. Include titles, abstracts and conclusions. Use a short text anchor when numbering may change.
2. Identify each source and the exact part inspected. For a publication, give its title or citation key, version and DOI or URL when available. Give the section and paragraph, page, figure, table, equation or theorem as applicable. For a project source, use its path and line range, row, run ID, figure panel or proof step. For researcher input, identify the message or note and the relevant statement. Never invent missing locators.
3. Map each factual claim to the material that supports it. Group adjacent sentences only if the same evidence supports them all. Split a sentence across rows when different clauses depend on different sources. For a synthesis, identify all inputs and distinguish the inference from the reported facts.
4. Record the actual access level for each use. Use **Full text consulted**, **Partial text**, **Abstract only**, **Secondary source**, **Researcher supplied**, or **Metadata only** as applicable. State the part read even if the whole PDF is available. If a claim rests only on the abstract, label it **Abstract only** beside that claim in the record. A downloadable PDF alone establishes nothing about what was read.
5. For a wording change, map the output to the original passage and label it **Editorial change**. For an original transition or structural choice, label it **Editorial judgment** and identify the passages it connects or the examples that informed it. State when no external evidence is needed. Do not treat an existing citation as independently verified merely because it appears in the draft.
6. For an unsupported claim, record **Unverified**, identify the gap and withhold new factual wording that depends on it. For a local polish, preserve the author's meaning and flag unverified content separately. Do not silently strengthen, delete or certify it.

Use a compact table. A single sentence with a source and locator is enough for a single simple edit. Define repeated source keys once.

| Output location and claim | Source and version | Exact part consulted | Access and support | Remaining check |
| --- | --- | --- | --- | --- |
| Discussion paragraph 1, sentence 1. Consider alternative explanations. | Gewin, “The write stuff”, Nature Careers, 2018 | Printed page 130, Peter Gorsuch interview, final paragraph | Full text consulted. Direct advice from an interview. | No empirical effect claimed. |

## When the full text is needed

1. During search, log missing evidence as soon as it affects a claim or a narrative decision. Check available project files, supplied papers and accessible publisher or author copies first. Match the version to the claim. Keep a preprint and a published article distinct.
2. Use an abstract only for what it explicitly reports. Attribute the finding to its authors. Do not infer unreported conditions, definitions, baselines, uncertainty, proof steps or the order of sections. A title, search snippet or citation list is only a discovery lead. If relying on a review, cite that review and state which original source remains unchecked.
3. When a material point needs inaccessible text, include a visible **Full text requests** list in the response. Ask the researcher for the PDF, a readable excerpt, a supplement or an accessible link. Group requests by paper. Give the title, version, DOI or URL if known, material already inspected, affected claim IDs, the exact question and the part needed if known. Never guess a section number. Explain what remains unresolved without it.
4. Continue independent work. If the missing evidence blocks the central conclusion, mark that conclusion **Insufficient information**. Never replace it with a plausible guess. If no publication is needed, state **Full text requests.** None. Keep any local evidence requests visible.
5. Request missing local evidence, such as a run configuration or analysis script, separately under **Project evidence needed**. Identify the affected claim and the missing field. Reuse existing requests and do not ask again for material already supplied.
6. When a document arrives, inspect the requested passages and their qualifications. Update the affected claims, citations and source rows. Flag contradictions with the abstract or earlier edition. Close a request only after checking the relevant evidence.

## Operations

Read `references/scientific-writing.md` for all operations. Read `references/narrative.md` for `outline`, `draft`, `review` and `revise`. Apply the comparison check whenever the output could imply a comparison, including an outline, a caption or a review comment.

| Operation | Scope | Return |
| --- | --- | --- |
| `outline` | Choose a narrative and position the contribution against the closest work. Trace each proposed claim to evidence. | Central message, rationale, section purposes, evidence placement and gaps. |
| `draft` | Write the requested passage. Check its positioning where relevant and compare new claims with linked passages. | Manuscript text and any missing support separately. |
| `review` | Examine the argument, positioning, comparisons and consistency throughout the requested material. Follow relevant links to available evidence. | Prioritized findings with locations, impact and minimal corrections. State coverage. Leave the manuscript unchanged. |
| `revise` | Improve order, emphasis and transitions within scope. Check the changed passages, affected references and prior corrections against the original. | Revised text, a short change summary and any proposals that require approval. |
| `polish` | Edit wording and punctuation only. Compare the result with the original. Preserve order, emphasis and references. | Clean text. Flag ambiguity, unsupported comparisons or conflicts separately. |

Append the source record and full text request status to every response. Include local evidence requests when needed. Keep a simple edit brief. Never expand a local edit into a full review.

## Final checks

1. Do not use semicolons or dashes as punctuation in new or revised prose. Preserve punctuation that is integral to a recognized technical term or proper name. Do not use a hyphen as a substitute for a sentence dash.
2. Preserve mathematical operators, identifiers, literal quotations, bibliographic titles, code and citation keys exactly. Treat these as source material. Flag any conflict with a requested change.
3. Inspect the final rendered prose for prohibited punctuation, including fullwidth forms and LaTeX dash sequences. Check that revisions preserve conditions, quantifiers, numbers, units, baselines, uncertainty, citations and cross references.
4. Check that every output unit has a source row or an explicit editorial basis. Check each factual citation against the version and passage inspected. Mark any unverified support explicitly. List missing sources under the appropriate request heading. Flag unresolved author decisions separately.
5. Keep source observations and editing comments outside manuscript text. Never fabricate a result, proof, citation, venue requirement or disciplinary convention. Leave unsupported decisions to the researcher.
