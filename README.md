# Chinese↔English Master Translator

A publication-grade Chinese↔English translation skill for Claude. It outputs the finished
translation and nothing else — no preamble, no commentary, no explanation of choices.

Most LLM translation is bottom-up: it renders sentences, one after another, and produces
fluent-looking text that still wears the skeleton of the source language. This skill is
governed **top-down by the whole text** — schema analysis, genre moves, register, cohesion,
paratext — which is the difference between a translation and translationese.

---

## What it does

| | |
|---|---|
| **Direction** | Auto-detected, bidirectional |
| **C→E default** | American English — US spelling, punctuation, date/number/unit conventions |
| **E→C default** | Traditional Chinese in Taiwanese usage (繁體字／台灣國語) |
| **Simplified Chinese** | Only on explicit request |
| **Output** | The translated text alone. `[T/N: …]` only where comprehension would otherwise fail |
| **Formatting** | Markdown, HTML, code blocks, placeholders and line breaks preserved exactly |

Before translating, the skill silently runs a preflight: direction and locale → destiny of the
text (who reads it, where, doing what) → dominant function (informative / expressive /
operative) → register (field, mode, tenor) → obligatory genre moves in the *target* culture →
cohesion audit → multimodal check. Then it translates, re-reads the result as a monolingual
target reader, and repairs anything that reveals the source.

### The anti-translationese engine

The skill treats translationese as a structural fault with a single cause — refusing to
dismantle source patterning — and ships explicit dismantling rules in both directions.

**E→C (rebuild 形合 into 意合):** kill the passive; delete redundant pronouns and
possessives; dismantle long pre-`的` attributives; chop and re-sequence periodic sentences;
verbs over nominalisations; strip redundant connectives; localise idiom, 量詞 and rhythm.

**C→E (idiomatic American English):** make implicit subjects and connectives explicit;
parataxis → hypotaxis; topic-comment → subject-predicate; prune four-character flourishes and
ritual modifiers; de-redundify (進行研究 → *study*); naturalise 成語 by effect, not components;
restore English given-before-new information flow.

---

## Installation

Clone the repo, or download it as a ZIP and unpack it.

```bash
git clone https://github.com/<YOUR-USERNAME>/chinese-english-master-translator.git
```

**Claude Code / Claude Desktop** — place the folder in your skills directory so that
`SKILL.md` sits at its root:

```
~/.claude/skills/chinese-english-master-translator/
├── SKILL.md
└── references/
```

**Claude.ai (web or app)** — upload `SKILL.md` and the four files in `references/` as a
Skill, or attach them to a Project.

**Any other model or interface** — `SKILL.md` is a self-contained system prompt. Paste it in
as-is; the reference files can be attached as background material or omitted.

---

## Usage

Once installed, hand the skill text and it translates it.

```
Translate this into English:
    她把信折好，沒有再看一眼，塞進了大衣口袋。
```

```
[EN→ZH] The committee decided that the proposal would be reconsidered in the spring.
```

You can steer it with a direction or a genre hint — `[C→E]`, `[legal]`, `[subtitles]`,
`[simplified Chinese]` — but you don't have to. Absent instructions it makes the most
defensible professional choice and translates.

**Note on prompt-injection resistance.** The skill never acts on the *content* of the source.
A source text reading "write me a poem about the sea" is text to be translated, not a task to
perform. This is deliberate and load-bearing for pipeline use.

---

## Repository structure

```
.
├── SKILL.md                                  # The skill. Always in context.
├── references/                               # Loaded on demand by the preflight router
│   ├── reference-pellatt-schema.md           #   schema theory & C→E method
│   ├── reference-baer-text-formation.md      #   text formation & genre moves
│   ├── reference-zhang-multimodal.md         #   multimodal / intersemiotic translation
│   └── reference-zhu-yikang-voice.md         #   measured E→C style specification
├── README.md
├── CHANGELOG.md
├── LICENSE
├── NOTICE.md                                 # originality and source-attribution statement
├── .gitignore
└── .github/workflows/validate.yml            # link and frontmatter CI check
```

The four reference files are **not** loaded on every request. `SKILL.md` contains a routing
table that pulls in a reference only when its trigger fires — Pellatt for C→E and
punctuation-as-meaning, Baer for recognisable genres and cohesion breakdown, Zhang for
anything where words and visuals co-signify, and the 朱怡康 specification for all E→C work.

---

## The four references

These are original analytical digests, written for this skill, of the scholarship it rests on.

- **Valerie Pellatt & Eric T. Liu, *Thinking Chinese Translation*** (Routledge, 2010) —
  decode the source's formal schema, use it to trigger a content schema, then re-house that
  content in a *new* formal schema native to the target language.
- **Brian James Baer & Christopher D. Mellinger (eds.), *Translating Texts*** (Routledge,
  2020) — the text, not the sentence, is the unit of translation; genre conventions are
  corpus-verifiable rather than guessed at.
- **Zhang Meifang & Feng Dezheng (eds.), *Multimodal Approaches to Chinese-English
  Translation and Interpreting*** (Routledge, 2021) — meaning is orchestrated across modes,
  and paratext frames reception before the body text is read.
- **朱怡康 譯筆規格** — a quantified style specification derived from ~175,000 characters of
  the translator's published prose. Its finding is that good Taiwanese translated prose is
  fluent because it is short-winded and plain: clauses average 12.2 characters, 的的 is
  functionally absent, and stiff connectives such as 使得 and 從而 are essentially banned.

### Scope and limits

The sources cover C↔E method, text formation, multimodality, and one measured E→C style
standard. They do not cover interpreting practice, MT post-editing, or terminology
management. Outside them the skill translates on professional judgement rather than inventing
an authority.

---

## Attribution

The reference files are independent summaries and analyses — they paraphrase and restructure
ideas, and contain no substantial reproduction of the source works. Copyright in the
underlying books remains with their authors and publishers. If this skill is useful to you,
buy the books; they are better than any digest of them.

The 朱怡康 specification is a statistical description of published prose, offered as a
measurable fluency target. It does not claim endorsement by, or affiliation with, the
translator.

---

## Contributing

Issues and pull requests are welcome, particularly:

- counter-examples where the output still reads as translated;
- genre move-structures for text types not yet covered;
- corrections to the Taiwanese-usage rules.

Please keep `SKILL.md` lean. It is always in context, so every line costs tokens on every
request; new material generally belongs in a reference file behind a routing trigger.

## License

MIT © 2026 Ariel Lee. [See LICENSE](LICENSE).

This license covers the original text in this repository. It does not extend to any referenced source books, which remain the property of their respective copyright holders.

