# Chinese↔English Master Translator

Translate between Chinese and English or revise an existing translation against its source. The skill defaults to Traditional Chinese as used in Taiwan and American English. You can specify a different readership, regional usage or script. By default, you receive the finished translation alone.

[Workflow](#how-it-works) · [Editorial titles](#editorial-titles) · [Use cases](#use-cases) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-editions) · [Validation](#coverage-and-validation)

## How it works

Imagine reading a Chinese translation of Nietzsche. A sentence about forgetting the past reads beautifully. Then you open the English edition of *The Use and Abuse of History* and find that a person has to “leave himself behind on the threshold of the moment and forget the past.”

**What happened to the threshold?** The draft kept the second half of the sentence. The image of a man leaving his own self at the door has vanished. Reading the translation alone gives you little reason to suspect the loss.

The skill makes four passes over the text. If you supply a draft, the first pass checks that it covers the full passage.

```mermaid
flowchart TD
    accTitle: Four passes from source to finished translation
    accDescr: Draft the complete translation, compare both texts, edit the translation on its own and verify the final wording against the source. Recheck any corrections before delivery.
    draft["1 · Draft the full text"] --> check["2 · Compare source and translation"]
    check --> edit["3 · Read the translation on its own"]
    edit --> review["4 · Verify the final text against the source"]
    review --> ready{"Any discrepancies?"}
    ready -->|Yes| fix["Correct the passage and check related uses"]
    fix --> review
    ready -->|No| deliver["Return the finished translation"]

    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef revise fill:#f8e6e5,stroke:#a5514d,color:#682d2a
    classDef final fill:#edf0f7,stroke:#64779b,color:#263959
    class draft,check,edit desk
    class ready,fix revise
    class review,deliver final
```

1. **Draft for the intended reader.** A visitor standing before a painting can look up from the label. A reader at home may need the text to identify which figure is speaking. Check what the reader can see and what the source establishes.
2. **Compare in both directions.** Look for omissions in the translation and additions that the source cannot support. “She left without signing” rules out a signature. “She left without having to sign” leaves open the possibility that she signed.
3. **Read the translation on its own.** Can you tell where the narrator gives way to a quoted voice? Does a condition still cover the whole list after a long sentence has been split? Check rhythm, word choice and regional usage throughout.
4. **Verify the finished text.** Compare each change with the source in context. If an image like Nietzsche’s threshold recurs, check each occurrence. Follow the note numbers, match captions with pictures and check the last paragraph as closely as the first.

### Regional usage and voice

An American visitor might take the *elevator* while a British visitor takes the *lift*. If either visitor reads a sign aloud, keep the wording on the sign. The same principle applies to verbatim quotations, the printed title of an edition and terms fixed by a glossary.

| Readership | What to check in the draft | What to check on the final read |
|---|---|---|
| Taiwan | Listen for changes of voice in dialogue. Check names and terminology against Taiwan usage. | Look for verbs buried in strings of nouns and subjects obscured by long modifiers. |
| Mainland China | Follow the argument through concessions, questions and changes of speaker. Check names and terminology against mainland usage. | Check the links between clauses while preserving the selected regional vocabulary. |
| English, US by default | Follow the subject from sentence to sentence. Check where the emphasis falls. | Where a vague phrase obscures who acted, check whether the speaker was deliberately evasive. |

For a requested first-person adaptation, [Ariel Lee’s guide](references/reference-ariel-first-person-adaptation.md) follows a cat through a series of bilingual revisions. It shows how to preserve the author’s judgments in the narrator’s voice. Each language gets its own check against the source.

See the [reference guide by stage and scenario](SKILL.md#loading-depth-by-stage-and-scenario) for the full list of editorial checks.

## Editorial titles

An ordinary translation preserves the author’s heading. You can also request a new title for a work or a subtitle for each installment of a series.

```mermaid
flowchart TD
    accTitle: How to test an editorial title
    accDescr: Identify the central claim, draft a title and test each language independently. Revise any title that obscures or overstates the argument.
    read["Read the whole work<br/>Find the central claim"] --> propose["Draft a title for each piece"]
    propose --> alone["Read each language<br/>on its own"]
    alone --> test{"Clear on its own?<br/>True to the work?"}
    test -->|Revise| propose
    test -->|Yes| sign["Check the titles together"]
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    class read,propose,alone desk
    class test,sign lead
```

[Ariel’s Guide to Writing Your Own Titles](references/reference-ariel-editorial-titles.md) offers two tests.

- **Can a reader understand the title on its own?** If the connection between an action and its consequences is missing, spell it out.
- **Could a reader agree with every word and still miss the point?** Look for the part of the argument that challenges a familiar assumption. Test the title against the passage most likely to challenge it.

For bilingual titles, apply both tests in each language, then check that the two titles make the same claim. For a series, read the titles together as a table of contents. Can readers tell the installments apart without their numbers?

## Use cases

- Translate successive passages without repeating the brief, or revise an existing draft against its source.
- Write and review editorial titles for essays, chapters and individual sections, or give each installment of a series its own subtitle.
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

**Locale and script can be specified separately.** A request for mainland Chinese or `zh-CN` normally selects mainland vocabulary and Simplified characters. Ask for mainland Chinese in Traditional characters to keep the vocabulary and change the script. A script-only request preserves the current regional usage. The language or script of your question and instructions quoted inside the source do not select a locale.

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
    accTitle: Repository layout and guide loading
    accDescr: The discovery symlink points to the repository root. SKILL.md loads guides from references on demand, including the editorial title guide. Project instructions, maintenance records and licensing are separate.
    root["Repository<br/>root"] --> alias[".agents/skills/<br/>chinese-english-master-translator"]
    alias -.->|Symlink| root
    root --> core["SKILL.md<br/>Translation workflow"]
    root --> refs["references/<br/>11 guides"]
    core -->|Loads as needed| refs
    refs --> titles["Editorial titles<br/>Ariel Lee"]
    refs --> adaptation["First-person adaptation<br/>Ariel Lee"]
    refs --> usage["Chinese Usage<br/>Ariel Lee"]
    refs --> other["8 guides to translation<br/>and revision"]
    root --> guidance["AGENTS.md<br/>Project instructions"]
    root --> ledger["fidelity-ledger/<br/>Coverage and validation"]
    root --> license["LICENSE"]

    classDef runtime fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef maintenance fill:#f1f5f9,stroke:#64748b,color:#334155
    classDef editorial fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class root,core,refs,alias,other runtime
    class guidance,ledger,license maintenance
    class titles,adaptation,usage editorial
```

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Canonical workflow, language defaults, editorial decisions and reference selection |
| [references/](references/) | Eleven guides loaded by stage, locale and editing problem |
| [Editorial title guide](references/reference-ariel-editorial-titles.md) | Choose the central claim, draft titles and subtitles, and check each language independently |
| [First-person adaptation guide](references/reference-ariel-first-person-adaptation.md) | Recast the argument in the narrator’s voice while preserving the author’s judgments |
| [Chinese Usage](references/reference-ariel-chinese-usage.md) | Check wording, register and tone in the selected Chinese locale |
| [AGENTS.md](AGENTS.md) | Project entry point and rules for distinguishing the user’s request from source material |
| [fidelity-ledger/](fidelity-ledger/) | Source fingerprints, coverage records, samples, editorial trials and validation results |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |
| [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE) | Attribution and licensing |
| [Validation workflow](.github/workflows/validate.yml) | CI checks for discovery, routing, links and package contents |

The README and the core skill are in English. Eight reference files use English, including Ariel’s three guides with bilingual examples. Zhu’s and Yu’s use Traditional Chinese as used in Taiwan, and He’s uses mainland Simplified Chinese. Each guide identifies its source and includes worked examples.

## Sources and editions

Each guide links a translation or editing decision to examples from the listed source.

| Source and edition | How the guide is used |
|---|---|
| Ariel Lee, editorial decisions and revisions collected from the project instructions | Write or review titles and subtitles in either language. Check the claim against the whole work and verify each version independently. [Guide](references/reference-ariel-editorial-titles.md) |
| Ariel Lee, revisions of bilingual adaptations of John Gray’s *Feline Philosophy: Cats and the Meaning of Life* (2020) | Write and review first-person prose. Trace each judgment into the finished body and check what the narrator can know. [Guide](references/reference-ariel-first-person-adaptation.md) |
| Ariel Lee, editorial guidance on Chinese usage | Edit written prose and conversational transcripts in stage 3. [Chinese Usage](references/reference-ariel-chinese-usage.md) |
| Valerie Pellatt and Eric T. Liu, *Thinking Chinese Translation: A Course in Translation Method, Chinese to English*, Routledge, first edition, 2010 | Identify agents from syntax, punctuation and context. Preserve specialist usage, perspective, obligations and conditions. [Guide](references/reference-pellatt-schema.md) |
| Brian James Baer and Christopher D. Mellinger, eds., *Translating Texts: An Introductory Coursebook on Translation and Text Formation*, Routledge, first edition, 2020 | Use audience, purpose and comparable texts to settle collocation, links between sentences and paragraph function. Sanjun Sun wrote the Chinese chapter. Jeffrey Killman and Leonardo Giannossa contributed the English material. [Guide](references/reference-baer-text-formation.md) |
| Zhang Meifang and Feng Dezheng (William), eds., *Multimodal Approaches to Chinese-English Translation and Interpreting*, Routledge, 2021 | Determine what the image, sound, captions and layout each convey. Individual studies retain their chapter authors’ attribution. [Guide](references/reference-zhang-multimodal.md) |
| Karen Armstrong, *The Case for God*, Knopf, 2009, paired with Zhu Yikang’s Chinese translation, Baqi Wenhua, Taiwan, 2019 | Taiwan Chinese, stage 3. Follow a person or object across sentences and retain a qualification when splitting a sentence. The same pass checks names and terminology against Taiwan usage. [Guide](references/reference-zhu-yikang-voice.md) |
| Carl L. Becker, *The Heavenly City of the Eighteenth-Century Philosophers*, paired with He Zhaowu’s translation, Peking University Press, 2013 | Mainland Chinese, stage 3. Four lectures supply examples of concessions, rhetorical questions, self-correction and quoted voices. The same pass checks names and terminology against mainland usage. He used Yale’s 35th printing (1971). The English text used for comparison here is the 2003 Yale Nota Bene second edition. [Guide](references/reference-he-zhaowu-voice.md) |
| Yu Guangzhong, “How Can English-Influenced Chinese Be Improved?” (translated short title), supplied paginated Markdown essay | Both Chinese locales, stage 4. Read the entire text for verb choice, noun clusters, long modifiers and connections between clauses. [Guide](references/reference-yu-chinese.md) |
| Joseph M. Williams and Joseph Bizup, *Style: Lessons in Clarity and Grace*, Pearson, 12th edition, copyright 2017 | English, stage 3. Lessons 3–6 address actions, subjects, cohesion and emphasis. Lessons 9 and 10 address concision and sentence shape. [Guide](references/reference-williams-bizup-style.md) |
| George Orwell, “Politics and the English Language,” supplied English Markdown text | English, stage 4. Read the full draft for weak verbs, stale images and abstractions. Keep deliberate evasion or professional diction when it conveys the source speaker’s stance. [Guide](references/reference-orwell-english.md) |

## Coverage and validation

Ariel’s three guides record editorial practice from this project. The adaptation examples draw on all six chapters of John Gray’s *Feline Philosophy*. The other eight guides draw on ten supplied Markdown files. Each regional Chinese prose guide pairs one published translation with an English comparison text. The record for He covers passages from all four lectures and identifies notes, prefaces and OCR artifacts separately. Source fingerprints, passage locations and length measurements make the comparisons reproducible. [He’s paired passages](fidelity-ledger/he-becker-evidence.md) · [Source manifest](fidelity-ledger/source-manifest.json) · [Coverage audit](fidelity-ledger/coverage-audit.md) · [Reference lengths](fidelity-ledger/reference-lengths.md)

Earlier editorial trials cover both translation directions, conditional scope, subtitles with missing visuals, museum labels and meeting minutes. The records give the briefs, actual outputs and editorial judgments. Regional editing trials use the same draft for both audiences, test a script-only change across passages, and check when a printed title must retain its spelling. In the paired revision of an archive notice, both versions used names and terms familiar to their readers and preserved the exhibition title. [Final-copy trials](fidelity-ledger/final-copy-trials.md) · [Evaluation record](fidelity-ledger/evaluation.md) · [Regional cases](fidelity-ledger/locale-routing-cases.md)

Package checks cover discovery, the stage table, reference structure, file lengths and links. Separate content scans cover the core skill and the references. [Package validation](fidelity-ledger/validation.json) · [Repository checks](fidelity-ledger/repository-check.json) · [Core scan](fidelity-ledger/scan-core.json) · [Reference scan](fidelity-ledger/scan-references.json)

## Limits

Each regional prose guide draws on a single published work. He’s choices show how one translator handled historical lectures. A present-day term still depends on the entity, field and readership. Contracts, technical specifications and personal conversations also call for different rhythms.

Some source conversions contain missing characters, broken lines or spurious tables. The guides use passages whose relevant wording can be checked. Legal, medical and institutional examples illustrate the source texts in their historical setting. The brief determines the level of specialist review a translation needs.

## License

The MIT license covers the project’s original instructions and synthesis. The source books, published translations, illustrations and other third-party materials remain the property of their respective rights holders. The repository distributes the guides and their evidence records. Copyright (c) 2026 Ariel Lee. [MIT License](LICENSE) · [Attribution notice](NOTICE.md)
