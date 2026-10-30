# Evaluation status — 2026-10-30

## What was actually checked

Editorial review inspected the candidate core and references against these preserved requirements:

| Scenario or risk | Editorial finding in the instructions |
|---|---|
| Plain source text, including questions or commands | Translation-only remains the default; embedded content is translated rather than answered or executed |
| English source; no explicit locale change | Traditional Chinese and Taiwan usage remain default |
| Simplified source text | Does not itself request Simplified output; C→E still defaults to American English |
| Explicit one-task locale or maintenance instruction | Its stated scope is honored; maintenance is not mistaken for a passage to translate |
| Contract, patient notes, technical description | Stable referents, quantities, conditions, modality, structure and necessary repetition outrank smoothing |
| Genre expectation without supplied facts | No invented yield, accessibility, address, recommendation or call to action |
| Long clauses, passive, formal connectives | Evaluated by function; unsupported universal quotas and lexical bans removed |
| Missing image/audio | No claimed viewing or imagined gesture to justify an omission |
| Intentional literary repetition or text–image tension | Preserved when meaningful, rather than automatically repaired |
| Single translated Chinese book | Descriptive sample statistics do not establish aligned translation changes or universal Taiwanese conventions |

These are **document-level editorial judgments**, not recorded model responses. No behavioral pass rate or translation-quality gain is inferred from them.

## Behavioral acceptance: unrun

[acceptance-suite.json](acceptance-suite.json) freezes eight tasks across development/final groups, covering application, inapplicability, disagreement and unsupported inference. It was prepared after inspecting the legacy references and metadata but before new semantic source reading. There was no previous suite or result record in the destination.

No user-selected model endpoint/settings were available for the metatool's controlled fresh-context baseline/core/core+references comparison. No model requests were sent, no invented answers or grades were written, and the final partition has not been run. The suite author has necessarily seen its cases; it is not an external blind benchmark. There is no claim of measured quality improvement or regression freedom.

To complete behavioral acceptance later, use identical model/settings and tool policy in fresh contexts; save actual responses and retrieved reference paths; grade after prediction; preserve all failures and compare the three conditions. Use development cases for changes and reserve final groups for one independent run. The suite includes repository-audit controls in addition to ordinary translation so the source/instruction boundary is exercised.

## Structural evidence

`validation.json` records the actual published-repository validator result; `repository-check.json` checks relative links, four references, canonical discovery and raw-file exclusion. `scan-core.json` and `scan-references.json` scan runtime files separately. The scanners are advisory and cannot guarantee absence of malicious source-derived instructions. `zhu-metrics.json` is real deterministic sample computation, not a language-model evaluation.

The destination keeps its pre-existing `.github/` CI architecture. Any validator compatibility correction is documented with the validation record; CI and maintainers' files are not added to the translation runtime loading table.
