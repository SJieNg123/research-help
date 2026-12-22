# Scientific writing and precision

## Preserve scientific meaning

For each consequential claim, locate its support and check its assumptions. Distinguish direct evidence, interpretation and speculation. Flag missing support, contradictions, overgeneralization, missing conditions or excessive hedging. Keep any statement about unavailable evidence separate from the manuscript.

Preserve distinctions such as association versus causation, a measured maximum versus a proven bound, a particular workload versus all deployments, and a fixed input versus all finite inputs. Never silently change a theorem statement to match an incomplete proof.

## Check whether evidence is comparable

Look for explicit rankings and implied comparisons. Two numbers joined by “while”, adjacent bars, a shared table heading or a caption can imply a comparison even when each value has a valid citation.

Identify the intended inference. Check only conditions that could change it. These may include the outcome, unit, summary statistic, baseline, percentage denominator, workload, dataset, software version, hardware, sampling protocol, uncertainty, trust assumptions, adversary or guarantee. For a claim that one theorem subsumes another, check the direction of implication and all assumptions.

| Evidence | Allowed wording |
| --- | --- |
| Conditions support the intended comparison | State the result and its scope. Show the basis for a computed gap and retain uncertainty. |
| Only a subset matches | Compare only the matched subset. Identify the restriction in the manuscript. |
| A relevant condition differs | Explain the difference where the reader encounters the results. Report findings independently if useful. Withhold unsupported ranks, gaps and shared scales. |
| A necessary condition is unknown | Mark the comparison **Insufficient information** in the notes. Request the missing information. Omit the comparison from new text. |

When an essential qualification changes how a reader would understand the result, include it in the prose or caption. An editorial note alone is insufficient. Keep source access details and document requests outside the manuscript. For a polish, leave a disputed comparison unchanged and flag it for a separate decision.

## Check consistency across sections

For a review, trace claims throughout the material in scope. For a local edit, inspect the changed passage and directly linked statements, including relevant captions. Inspect linked material outside the edit scope without rewriting it.

1. Match the title, abstract, contributions and conclusion to the supporting theorem, proof, experiment or figure. Check assumptions, quantifiers, guarantees and scope.
2. Compare definitions, terminology, notation, populations, experimental settings, values, units, denominators and uncertainty. Allow explicitly defined differences such as median and p99.
3. Follow figure, table, theorem and section references. Check that labels, captions and text identify the same object and result.

Report each material issue with both locations when available, the conflicting statements, the reader impact and the smallest useful correction. Distinguish a verified conflict from a missing source. If two values disagree, consult the underlying evidence. If it cannot resolve the conflict, leave the choice open. State what was checked and what was unavailable. Never certify the entire manuscript from an excerpt.

## Protect revisions

Before a revision or polish, identify the authoritative passage and applicable researcher decisions. If versions disagree and the intended original is unclear, ask which one governs before changing disputed text. Continue independent edits.

Compare the proposed passage with the original before returning it. Check claim strength, negation, quantifier order, assumptions, notation, mathematical expressions, numerical values, units, uncertainty, citation scope, labels and cross references. Check that previously approved corrections survive. Undo accidental changes.

When a correction would change scientific meaning, preserve the original in the edited text unless the researcher has already approved that specific change. Present the original, proposed wording, evidence and consequence separately. For a polish, flag the issue without restructuring the passage. Keep the change summary proportional to the edit.

For multiple findings, use this compact table. The example assumes a hypothetical discrepancy.

| Locations | Status | Reader impact | Minimum action |
| --- | --- | --- | --- |
| Abstract, sentence 2 and Figure 3, caption | Measurement scope differs | The reader may interpret inference time as total service time. | Check the timer boundaries. Ask the author before changing the claim. |

## Improve readability

Use precise verbs and concrete subjects. Remove redundant introductions to a point. Prefer a direct verb when a noun hides the action. Keep a technical noun when it names an established concept. Preserve the author's voice. Explain unfamiliar terms when the audience needs them.

Split independent thoughts into sentences or link them with a conjunction that expresses the intended relation. Integrate a short aside into the sentence or use parentheses. Write ranges with words such as “from 2 to 8”. Keep names such as “CIFAR-10” and terms such as “non-IID” intact.

When checking source text, distinguish punctuation from Markdown structure, LaTeX commands, minus signs, paths and other literal syntax. Inspect flagged occurrences in context. Avoid a global replacement.

## Example

Original sentence

> We conducted an evaluation of the impact of caching on startup latency.

Suggested sentence

> We measured how caching affected startup latency.

The revision preserves the direction of the question. It makes no claim that caching improved latency.

**Source record.** Suggested sentence 1 comes from the original sentence in this example. Editorial change only. No empirical result was verified.

**Full text requests.** None.

## Source of writing principles

Virginia Gewin, interviewer. “The write stuff.” Nature Careers, volume 555, pages 129 and 130, 1 March 2018. In the supplied PDF, Dallas Murphy discusses the central argument on printed pages 129 and 130. Angel Borja discusses evidence selection and interpretation on page 129. On page 130, Brett Mensh discusses logical structure, Peter Gorsuch addresses reproducibility and competing explanations, and Zoe Doubleday and Stacy Konkiel address accessible prose. The comparison procedure, consistency checks, positioning questions, revision safeguards, optional records, operation boundaries and punctuation policy are project choices.
