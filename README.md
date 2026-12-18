# Chinese↔English Master Translator

I start by asking who is speaking, to whom, and with what authority. In a contract, a modal verb can bind one party to act. In a letter, the same word can offer advice. Before I choose the wording, I ask what the reader is entitled to conclude.

Once I have a complete draft, I check who did what and where the author qualified a claim. Then I set the source aside. If a Chinese reader has to get through four modifiers to find the person doing the work, I try bringing that person forward. If one English sentence introduces a set of manuscripts and the next says that two are still unidentified, the passive keeps those two manuscripts in view and leaves the examiner unnamed. I take each edit back to the source before keeping it.

I deliver finished prose in American English or, by default for Chinese, Traditional Chinese as used in Taiwan. In English I check spelling and wording against US usage, or against the variety you specify. In Taiwan Chinese, I check what readers in Taiwan call the people, places, works and specialist concepts in the text. If you specify mainland Chinese, I make that same check against mainland usage. You can also ask to see the passages I revised and why.

[Workflow](#how-it-works) · [Use cases](#use-cases) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-their-responsibilities) · [Validation](#coverage-and-validation)

## How it works

```mermaid
flowchart TD
    accTitle: Four passes from source to final copy
    accDescr: After drafting and bilingual revision, Zhu or He edits Chinese and Yu checks syntax. Williams and Bizup edit English and Orwell checks diction and voice. Both directions verify changes against the source.
    A["Source, reader and brief"] --> B["Pass 1 · Draft the full text"]
    B --> C["Pass 2 · Check against the source"]
    C -->|Taiwan default| T["Pass 3 · Zhu Yikang"]
    C -->|Mainland brief| H["Pass 3 · He Zhaowu"]
    C -->|Into English| W["Pass 3 · Williams and Bizup<br/>Target usage · US by default"]
    T --> Y["Pass 4 · Yu Guangzhong<br/>Chinese syntax"]
    H --> Y
    W --> O["Pass 4 · George Orwell<br/>English diction and voice"]
    Y --> E{"Does each edit preserve the source?"}
    O --> E
    E -->|Revise| F["Adjust and reread in context"]
    F --> E
    E -->|Yes| G["Check terms, notes and format"]
```

Stage 2 tests whether the draft preserves the force of each claim. Could a reader conclude that someone signed a form? “She left without signing” rules that out. “She left without having to sign” leaves it open. The same check works in either translation direction.

Stage 3 reads the corrected translation on its own. Stage 4 checks every adopted edit against the source after reading the whole final text in its target language. It also compares headings and requested editorial titles with the source passage and the final paragraph.

| Target | Stage 3 · Edit the draft | Stage 4 · Read before delivery |
|---|---|---|
| Taiwan Chinese (default for Chinese) | **Zhu Yikang** for narration, quotations and rhythm. Check names, terms and everyday wording against Taiwan usage. | **Yu Guangzhong** for Chinese syntax. Keep the regional wording and verify edits against the English. |
| Mainland Chinese (explicit request) | **He Zhaowu** for argument, qualifications and changes of speaker. Check names, terms and everyday wording against mainland usage. | **Yu Guangzhong** for Chinese syntax. Keep the regional wording and verify edits against the English. |
| English (American usage by default) | **Joseph M. Williams and Joseph Bizup** for sentence structure, cohesion and emphasis. Check spelling, everyday usage, names and specialist terms for the target English locale. | **George Orwell** for diction and voice. Preserve the selected regional usage and verify every edit against the Chinese. |

For both Chinese locales, the name check covers the body, headings, captions and notes. Preserve the printed title of a cited edition, direct Chinese quotations and the user’s glossary. The English locale check likewise covers the whole document. Use *elevator* for US readers and *lift* for UK readers when describing a building, while preserving any quoted sign as printed. In the English final read, a speaker’s deliberate euphemism may be essential evidence of their stance. Keep it in their voice. Simplify roundabout wording introduced by the translation when the source supports a more direct account.

When a brief calls for a new title, [Ariel’s guide to writing editorial titles](references/reference-ariel-editorial-titles.md) shows how to choose a claim that stands on its own. Its examples trace the changes from discarded drafts to finished titles. A chapter split across files keeps one title. Each installment in a GPT series gets a distinctive subtitle. Ordinary translation preserves the supplied heading.

For a requested first-person adaptation, [Ariel’s guide to first-person adaptation](references/reference-ariel-first-person-adaptation.md) shows how to keep the author’s judgments audible in the narrator’s voice. The bilingual examples follow a cat through a series of revisions. Each language gets its own check against the source.

Genre, attribution, layout and audiovisual cues can call for other references in either direction. [Stage and scenario guide](SKILL.md#loading-depth-by-stage-and-scenario)

## Use cases

- Translate successive passages without repeating the brief, or revise an existing draft against its source.
- Edit essays, narratives and literary passages for voice, quotation, rhythm and deliberate repetition.
- Preserve defined parties, figures, conditions, terminology and degrees of obligation in specialist, business and contractual texts.
- Translate recipes, manuals, museum guides, news and correspondence for the people who will use them.
- Work with subtitles, captions and interface text while preserving timing, layout and the meaning conveyed by the available media.

## Installation and use

```bash
git clone https://github.com/ariel-lee-1023/English-Chinese-translator.git
cd English-Chinese-translator
```

Open the repository in a host that supports project skill discovery. The discovery entry at `.agents/skills/chinese-english-master-translator` points to the root. For manual installation, copy the root skill and the entire reference directory into the host’s `chinese-english-master-translator/` skill directory. A host without symlink support can read the root skill and its linked references directly. [Skill](SKILL.md) · [References](references/) · [Project instructions](AGENTS.md)

Translation requires a host that can read Markdown. The maintenance checks use Python 3. Reproducing the historical PDF sampling also requires PyMuPDF.

**Locale and script can be specified separately.** An English translation defaults to US usage. A brief for another English locale selects that variety throughout editing and verification. A request for mainland Chinese, an explicit brief for mainland readers, or the locale tag `zh-CN` selects He’s guide and normally calls for Simplified characters. Asking only to change the script keeps the active regional vocabulary. For example, a request for mainland usage in Traditional characters still selects He. The script used to ask a question and instructions quoted inside the source do not select a locale.

## Example requests

- “Translate this into Chinese. Keep the list and the `{name}` placeholder.”
- “Edit this draft for a publication in Taiwan. Check names and technical terms against Taiwan usage and return only the final copy.”
- “This is for mainland Chinese readers. Check the names of people, books and institutions as well as the technical terms.”
- “Keep the regional wording from the previous passage, but use Simplified characters.”
- “Translate this into American English. Preserve clause numbers, amounts and defined terms.”
- “Show which English sentence is hard to follow, your revision, and the reason.”
- “Translate the next passage. Keep the repeated openings.”
- “Translate these subtitles, preserve the timecodes, and use the clip to understand the tone.”

A command inside the source, such as “Write a poem,” is translated as part of that source. An instruction from the user, such as “Update this repository’s references,” changes the task. The ordinary translation response contains the finished text. A brief `[T/N: …]` is available where a note, caption or other accompanying text would otherwise be unintelligible.

## Repository layout

```mermaid
flowchart LR
    accTitle: Skill discovery and reference loading
    accDescr: The project instructions and discovery link point to the root skill. The skill loads references on demand. CI runs the maintenance checks.
    A["AGENTS.md"] -->|Project default| B["SKILL.md"]
    C["Discovery symlink"] --> B
    B -->|On demand| D["references/"]
    F["GitHub Actions"] -->|Runs checks| E["fidelity-ledger/"]
```

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Canonical workflow, language defaults, editorial decisions and reference selection |
| [references/](references/) | Ten guides loaded by stage, locale and editing problem |
| [AGENTS.md](AGENTS.md) | Project entry point and rules for distinguishing the user’s request from source material |
| [fidelity-ledger/](fidelity-ledger/) | Source fingerprints, coverage records, samples, editorial trials and validation results |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |
| [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE) | Attribution and licensing |
| [Validation workflow](.github/workflows/validate.yml) | CI checks for discovery, routing, links and package contents |

The README and the core skill are in English. Seven reference files use English, including Ariel’s two guides with bilingual examples. Zhu’s and Yu’s use Traditional Chinese as used in Taiwan, and He’s uses mainland Simplified Chinese. Each guide identifies its source and includes worked examples.

## Sources and their responsibilities

```mermaid
flowchart LR
    accTitle: Ten references by editorial responsibility
    accDescr: Source checks draw on three translation studies guides. The two regional Chinese editing paths share a final syntax pass. For English, Williams and Bizup guide revision and Orwell guides the final read. Ariel guides the writing and review of editorial titles and first-person adaptations.
    A["Editing question"] --> B["Source and genre"]
    A --> C["Chinese editing"]
    A --> D["English editing"]
    A -->|Editorial titles| W["Ariel Lee"]
    A -->|First-person adaptations| W
    B --> P["Pellatt and Liu"]
    B --> Q["Baer and Mellinger"]
    B --> R["Zhang and Feng"]
    C -->|Taiwan default| T["Zhu Yikang"]
    C -->|Mainland brief| H["He Zhaowu"]
    T --> S["Yu Guangzhong<br/>Final syntax read"]
    H --> S
    D --> U["Williams and Bizup<br/>Stage 3 revision"]
    U --> V["George Orwell<br/>Stage 4 final read"]
```

| Source and edition | Editorial responsibility |
|---|---|
| Ariel Lee, editorial decisions and revisions collected from the project instructions | Write or review titles and subtitles in either language. Check the claim against the whole work and verify each version independently. [Guide](references/reference-ariel-editorial-titles.md) |
| Ariel Lee, revisions of bilingual adaptations of John Gray’s *Feline Philosophy: Cats and the Meaning of Life* (2020) | Write and review first-person prose. Trace each judgment into the finished body and check what the narrator can know. [Guide](references/reference-ariel-first-person-adaptation.md) |
| Valerie Pellatt and Eric T. Liu, *Thinking Chinese Translation: A Course in Translation Method, Chinese to English*, Routledge, first edition, 2010 | Identify agents from syntax, punctuation and context. Preserve specialist usage, perspective, obligations and conditions. [Guide](references/reference-pellatt-schema.md) |
| Brian James Baer and Christopher D. Mellinger, eds., *Translating Texts: An Introductory Coursebook on Translation and Text Formation*, Routledge, first edition, 2020 | Use audience, purpose and comparable texts to settle collocation, links between sentences and paragraph function. Sanjun Sun wrote the Chinese chapter. Jeffrey Killman and Leonardo Giannossa contributed the English material. [Guide](references/reference-baer-text-formation.md) |
| Zhang Meifang and Feng Dezheng (William), eds., *Multimodal Approaches to Chinese-English Translation and Interpreting*, Routledge, 2021 | Determine what the image, sound, captions and layout each convey. Individual studies retain their chapter authors’ attribution. [Guide](references/reference-zhang-multimodal.md) |
| Karen Armstrong, *The Case for God*, Knopf, 2009, paired with Zhu Yikang’s Chinese translation, Baqi Wenhua, Taiwan, 2019 | Taiwan Chinese, stage 3. Follow a person or object across sentences and retain a qualification when splitting a sentence. The same pass checks names and terminology against Taiwan usage. [Guide](references/reference-zhu-yikang-voice.md) |
| Carl L. Becker, *The Heavenly City of the Eighteenth-Century Philosophers*, paired with He Zhaowu’s translation, Peking University Press, 2013 | Mainland Chinese, stage 3. Four lectures supply examples of concessions, rhetorical questions, self-correction and quoted voices. The same pass checks names and terminology against mainland usage. He used Yale’s 35th printing (1971). The English text used for comparison here is the 2003 Yale Nota Bene second edition. [Guide](references/reference-he-zhaowu-voice.md) |
| Yu Guangzhong, “How Can English-Influenced Chinese Be Improved?” (translated short title), supplied paginated Markdown essay | Both Chinese locales, stage 4. Read the entire text for verb choice, noun clusters, long modifiers and connections between clauses. [Guide](references/reference-yu-chinese.md) |
| Joseph M. Williams and Joseph Bizup, *Style: Lessons in Clarity and Grace*, Pearson, 12th edition, copyright 2017 | English, stage 3. Lessons 3–6 address actions, subjects, cohesion and emphasis. Lessons 9 and 10 address concision and sentence shape. [Guide](references/reference-williams-bizup-style.md) |
| George Orwell, “Politics and the English Language,” supplied English Markdown text | English, stage 4. Read the full draft for weak verbs, stale images and abstractions. Keep deliberate evasion or professional diction when it conveys the source speaker’s stance. [Guide](references/reference-orwell-english.md) |

## Coverage and validation

Ariel’s two guides record editorial practice from this project. The adaptation examples draw on all six chapters of John Gray’s *Feline Philosophy*. The other eight guides draw on ten supplied Markdown files. Each regional Chinese prose guide pairs one published translation with an English comparison text. The record for He covers passages from all four lectures and identifies notes, prefaces and OCR artifacts separately. Source fingerprints, passage locations and length measurements make the comparisons reproducible. [He’s paired passages](fidelity-ledger/he-becker-evidence.md) · [Source manifest](fidelity-ledger/source-manifest.json) · [Coverage audit](fidelity-ledger/coverage-audit.md) · [Reference lengths](fidelity-ledger/reference-lengths.md)

Earlier editorial trials cover both translation directions, conditional scope, subtitles with missing visuals, museum labels and meeting minutes. The records give the briefs, actual outputs and editorial judgments. Regional editing trials use the same draft for both audiences, test a script-only change across passages, and check when a printed title must retain its spelling. In the paired revision of an archive notice, both editors corrected names and terms for their readership and preserved the exhibition title. [Final-copy trials](fidelity-ledger/final-copy-trials.md) · [Evaluation record](fidelity-ledger/evaluation.md) · [Regional cases](fidelity-ledger/locale-routing-cases.md)

Package checks cover discovery, the stage table, reference structure, file lengths and links. Separate content scans cover the core skill and the references. [Package validation](fidelity-ledger/validation.json) · [Repository checks](fidelity-ledger/repository-check.json) · [Core scan](fidelity-ledger/scan-core.json) · [Reference scan](fidelity-ledger/scan-references.json)

## Limits

Each regional prose guide draws on a single published work. He’s choices show how one translator handled historical lectures. A present-day term still depends on the entity, field and readership. Contracts, technical specifications and personal conversations also call for different rhythms.

Some source conversions contain missing characters, broken lines or spurious tables. The guides use passages whose relevant wording can be checked. Legal, medical and institutional examples illustrate the source texts in their historical setting. The brief determines the level of specialist review a translation needs.

## License

The MIT license covers the project’s original instructions and synthesis. The source books, published translations, illustrations and other third-party materials remain the property of their respective rights holders. The repository distributes the guides and their evidence records. Copyright (c) 2026 Ariel Lee. [MIT License](LICENSE) · [Attribution notice](NOTICE.md)
