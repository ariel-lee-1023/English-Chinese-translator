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

[Unreleased]: https://github.com/<YOUR-USERNAME>/chinese-english-master-translator/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/<YOUR-USERNAME>/chinese-english-master-translator/releases/tag/v1.0.0
