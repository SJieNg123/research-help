---
name: write-paper
description: Plan, draft, review, revise or polish a scientific manuscript. Examine how comparable papers present their contributions and adapt the argument to the field, audience and evidence. Trace each passage to the exact material consulted and flag missing full texts.
---

# Scientific writing

## Purpose

Help a reader understand what the study establishes, why it matters and where the result applies. Preserve the author's meaning and the strength of the evidence.

## Invocation

Accept `/write-paper [operation] [section or file] [context]`. Use an explicit operation when given. Otherwise infer it only when the intended action is clear. If the choice would change the author's claims or authorize an edit, clarify it first.

Use the manuscript language for manuscript text. Discuss decisions in the researcher's language. Return proposed text unless the researcher requests file edits. Do not run experiments, change research scope or approve a research stage.

## Before writing

1. Read the supplied text and find the relevant project sources. Look for a manuscript, results, proofs, figures, author notes and any scope or validation records. No specific file is required. Prefer the latest applicable evidence. Distinguish planned work from completed work.
2. Identify the field, intended readers, paper type, target venue if supplied and the contribution the evidence supports. Read `references/research-types.md`. Check how comparable papers guide readers to a result before choosing a structure or editing prose. Reuse a relevant previous assessment when the field, audience and contribution have not changed.
3. State the proposed central message in one sentence. Compare it with what the manuscript says. If they conflict, report the discrepancy before changing the main claim. When the evidence is incomplete, keep the claim provisional.
4. Apply the requested operation only. Do not turn a local edit into a full rewrite. If a missing source prevents a judgment, mark that item **Insufficient information**, explain the consequence and continue with the supported work.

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
4. Continue independent work. If the missing evidence blocks the central conclusion, mark that conclusion **Insufficient information**. Never replace it with a plausible guess. If no document is needed, state that there are no pending requests.
5. When a document arrives, inspect the requested passages and their qualifications. Update the affected claims, citations and source rows. Flag contradictions with the abstract or earlier edition. Close a request only after checking the relevant evidence.

## Operations

| Operation | Action | Return |
| --- | --- | --- |
| `outline` | Read `references/narrative.md`. Work backward from the supported message to the questions a reader needs answered. | Central message, narrative choice, section purposes, evidence placement and unresolved gaps. |
| `draft` | Read both writing references below. Write the requested passage from supplied or verified material. | Manuscript text. Identify missing support separately. |
| `review` | Read both writing references. Trace the argument and compare its claims with the available evidence. | Prioritized findings with locations, reader impact and the smallest useful correction. Leave the manuscript unchanged. |
| `revise` | Read both writing references. Improve order, emphasis and transitions within the requested scope. | Revised passage and a short summary of material changes. Flag proposed changes to scientific meaning for author approval. |
| `polish` | Read `references/scientific-writing.md`. Improve wording and punctuation only. Preserve order, emphasis, claims, references and notation. | Clean text. Flag ambiguity separately if a safe edit is impossible. |

The two writing references are `references/narrative.md` and `references/scientific-writing.md`. For all five operations, append the source record and full text request status to the return items in the table. Apply the final checks below.

## Final checks

1. Do not use semicolons or dashes as punctuation in new or revised prose. Preserve punctuation that is integral to a recognized technical term or proper name. Do not use a hyphen as a substitute for a sentence dash.
2. Preserve mathematical operators, identifiers, literal quotations, bibliographic titles, code and citation keys exactly. Treat these as source material. Flag any conflict with a requested change.
3. Inspect the final rendered prose for prohibited punctuation, including fullwidth forms and LaTeX dash sequences. Check that revisions preserve conditions, quantifiers, numbers, units, baselines, uncertainty, citations and cross references.
4. Check that every output unit has a source row or an explicit editorial basis. Verify that every factual citation matches the stated version, locator and claim strength. Check that unresolved dependencies appear in the request list.
5. Keep source observations and editing comments outside manuscript text. Never fabricate a result, proof, citation, venue requirement or disciplinary convention. Leave unsupported decisions to the researcher.

Save the outline to `research/OUTLINE.md` only when requested. Reuse an existing outline when applicable. Include the source record and open requests with any saved outline. For a clean manuscript, deliver these notes separately in the response. Create an additional file only if requested.
