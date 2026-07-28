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

[Unreleased]: https://github.com/ariel-lee-1023/English-Chinese-translator/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/ariel-lee-1023/English-Chinese-translator/releases/tag/v1.0.0
