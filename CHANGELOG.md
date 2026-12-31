# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

For a skill, the version numbers are read as follows:

- **MAJOR** — a change to the system role, output contract, or directional defaults that
  would alter the translation a user already relies on.
- **MINOR** — new rules, new reference material, new routing triggers; behaviour is extended
  but existing output is not overturned.
- **PATCH** — wording, typos, formatting, documentation.

## [Unreleased]

<!-- Add entries here as you work; move them into a version section on release. -->

### Changed — 2026-12-31

- Renamed the repository and skill to `Translator`. The translation workflow and language defaults are unchanged.

### Added — 2026-12-18

- Added [Ariel’s guide to first-person adaptation](references/reference-ariel-first-person-adaptation.md). Bilingual examples from *Feline Philosophy* show how to restore judgments lost in a change of voice and check each language against the original after revision.
- Moved Ariel’s editorial title rules, draft comparisons and GPT series templates into [a dedicated guide](references/reference-ariel-editorial-titles.md). The skill loads it when writing or reviewing editorial titles and checks the finished wording in both languages. Ordinary heading translation keeps the source wording and form.

### Changed — 2026-12-16

- Distinguish the appeal of an action from the author's judgment of it. Check that a central metaphor retains its force across the title, argument and conclusion.
- Check whose expectations a connective introduces. Preserve understated irony when the author lets readers draw the contrast from two facts.
- Choose between *bì* and *bìxū* by reading the sentence for cadence and checking whether it expresses a requirement, a prediction or an inference.
- Keep idioms that convey the author's meaning and tone. When a draft misses the force of a modal, try restoring it in place and check the result against the original phrasing and rhythm.
- Separate what a person needs from what a rule requires and what a speaker considers necessary. Preserve the person concerned when translating “need not.”
- The four-pass workflow now checks whether the source and translation allow the same conclusions about what happened, what was required and what was permitted. The final pass checks translated headings and requested editorial titles against the original passage and the finished translation.

### Added — 2026-12-06

- Added a mainland Chinese stage 3 guide drawn from paired passages in all four Becker lectures and He Zhaowu’s translation. An explicit mainland Chinese brief selects this guide. The default Zhu Yikang pass now explicitly checks names and terminology against Taiwan usage, and the He pass checks them against mainland usage. Both routes use Yu Guangzhong for the stage 4 syntax read. The README and core skill are in English.

### Changed — 2026-12-06

- Assigned George Orwell to the default stage 4 read of the full English translation. Williams and Bizup guide stage 3 revision and check spelling, everyday wording, names and terminology for the target English locale, American by default. The final pass preserves that locale while checking diction, agency and voice against the Chinese source.

### Changed — 2026-12-01

- Distilled the five English guides directly from the supplied English texts. The two Taiwan Chinese guides use Chinese headings and prose. Recorded the source and writing language per file.

- Made drafting, bilingual revision, target-only editing and source-checked sign-off explicit for both directions. Added local diagnostics, revision choices and delivery checks.
- Reworked the four existing references against the supplied Markdown versions. Added references for 余光中, Williams and Bizup (12th edition, Lessons 3–6 and 9–10), and Orwell.
- Added source-located examples, counterexamples and comparative editing trials.
- Assigned Zhu Yikang to stage 3 Chinese prose revision and Yu Guangzhong to the stage 4 grammar read. The reference router now specifies stage, direction and scenario for all seven guides.
- Replaced the chapter-by-chapter Zhu reference with a Chinese prose revision manual. The source manifest pairs the published translation with Armstrong’s English original.

### Added — 2026-10-30
- Expanded Pellatt & Liu coverage of technical consistency, legal clause scope, and the previously omitted business chapter: obligations, party identity, deadlines and forensic revision.
- Added English-side genre comparisons and exceptions to the Baer & Mellinger reference, including thank-you letters without an action request and image-organized manuals.
- Added Luo Tian's rhetorical-figure model and cross-modal transfer limits; qualified gaze findings and dynamic-video analysis.
- Added `fidelity-ledger/` with source hashes, targeted reading/coverage records, reproducible Chinese-side style sampling and an eight-task acceptance suite. Controlled model comparisons remain unrun.

### Changed — 2026-10-30
- Preserved the translation-only task, American English C→E default, and Traditional Chinese/Taiwan E→C default. Clarified the existing distinction between source text and explicit user controls.
- Replaced universal passive, clause-length and connective prohibitions with context-sensitive fidelity rules. Genre and multimodal methods no longer imply permission to invent, delete or redesign content.
- Replaced unverifiable whole-book style rates with a bounded 24-page observation; no claim of aligned English–Chinese transformations.
- Reworked the README around the translator's reasoning and preserved existing repository architecture. Corrected the discovery alias to match the unchanged skill slug; retained the existing local AGENTS instructions.

### Fixed
- Repository layout now matches the one documented in `README.md` and already referenced by
  `SKILL.md`. The four reference files sat at the repository root while the preflight router
  addressed them as `references/…`, so every on-demand load resolved to nothing. Moved into
  `references/`; no file contents changed.
- `validate.yml` sat at the repository root, where GitHub Actions never runs it. Moved to
  `.github/workflows/validate.yml`, the location this changelog already claimed for it.
- Added the `.gitignore` the layout block already listed.
- Changelog comparison links pointed at a `<YOUR-USERNAME>` placeholder and the wrong repository
  name.

## [1.0.0] — 2026-07-23

Initial public release.

### Added

- `SKILL.md` — the translator skill: system role, silent preflight router, core principles,
  directional and locale rules, anti-translationese rules for both directions, cross-source
  topic index, and a stated scope limit.
- Output contract: the finished translation and nothing else; `[T/N: …]` permitted only where
  an embedded note or paratextual element would otherwise fail comprehension.
- Prompt-injection resistance: the content of the source is never acted on, only translated.
- Directional defaults — C→E to American English; E→C to Traditional Chinese in Taiwanese
  usage; Simplified Chinese only on explicit request.
- `references/reference-pellatt-schema.md` — schema theory and C→E method after Pellatt & Liu.
- `references/reference-baer-text-formation.md` — text formation, genre moves and cohesion
  after Baer & Mellinger.
- `references/reference-zhang-multimodal.md` — multimodal and intersemiotic translation after
  Zhang & Feng.
- `references/reference-zhu-yikang-voice.md` — a measured E→C style specification derived from
  ~175,000 characters of 朱怡康's published prose.
- Repository scaffolding: `README.md`, `LICENSE`, `.gitignore`, this changelog, and a link
  and frontmatter check in `.github/workflows/`.

[Unreleased]: https://github.com/ariel-lee-1023/Translator/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/ariel-lee-1023/Translator/releases/tag/v1.0.0
