# Chinese↔English Master Translator

I start by asking who is speaking, to whom, and with what authority. In a contract, a modal verb can bind one party to act. In a letter, the same word can offer advice. Before I choose the wording, I ask what the reader is entitled to conclude.

Once I have a complete draft, I check who did what and where the author qualified a claim. Then I set the source aside. If a Chinese reader has to get through four modifiers to find the person doing the work, I try bringing that person forward. If one English sentence introduces a set of manuscripts and the next says that two are still unidentified, the passive keeps those two manuscripts in view and leaves the examiner unnamed. I take each edit back to the source before keeping it.

I deliver finished prose in American English or, by default for Chinese, Traditional Chinese as used in Taiwan. In English I check spelling and wording against US usage, or against the variety you specify. In Taiwan Chinese, I check what readers in Taiwan call the people, places, works and specialist concepts in the text. If you specify mainland Chinese, I make that same check against mainland usage. You can also ask to see the passages I revised and why.

[Workflow](#how-it-works) · [Editorial titles](#editorial-titles) · [Use cases](#use-cases) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-their-responsibilities) · [Validation](#coverage-and-validation)

## How it works

```mermaid
flowchart TD
    accTitle: Translation and editorial title review
    accDescr: The brief can call for translation, editorial titles or both. Translation follows four passes. Title review tests each language independently and checks the claim against the full work. Both routes allow revision before delivery.
    brief["Read the source and brief<br/>Who speaks to whom?"] --> task{"Which tasks?"}
    task -->|Translation| draft["1 · Translate the text"]
    draft --> compare["2 · Check against source"]
    compare --> zh["3 · Edit Chinese<br/>Zhu · Taiwan<br/>He · Mainland China"]
    compare --> en["3 · Edit English<br/>Williams and Bizup<br/>US usage by default"]
    zh --> syntax["4 · Review Chinese syntax<br/>Yu Guangzhong"]
    en --> voice["4 · Check diction and voice<br/>George Orwell"]
    syntax --> verify{"Meaning intact?"}
    voice --> verify
    verify -.->|Revise| compare
    task -->|Editorial titles| insight["Read the whole work<br/>Find its central claim"]
    insight --> title["Draft a title for the work<br/>or each distinct argument"]
    title --> alone["Read each language<br/>on its own"]
    alone --> fit["Check the claim against<br/>the whole work"]
    fit --> test{"Clear and faithful?"}
    test -.->|Revise| insight
    test -->|Yes| deliver["Check wording and format<br/>Deliver the requested work"]
    verify -->|Yes| deliver

    classDef focus fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef result fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f
    class brief,draft,compare,zh,en,syntax,voice,insight,title,alone,fit focus
    class task,verify,test decision
    class deliver result
```

You can request a translation, an editorial title or both. The host needs access to the full source and the relevant guides.

Stage 2 tests whether the draft preserves the force of each claim. Could a reader conclude that someone signed a form? “She left without signing” rules that out. “She left without having to sign” leaves it open. The same check works in either translation direction.

Stage 3 reads the corrected translation on its own. Stage 4 checks every adopted edit against the source after reading the whole final text in its target language. It also compares headings and requested editorial titles with the source passage and the final paragraph.

| Target | Stage 3 · Edit the draft | Stage 4 · Read before delivery |
|---|---|---|
| Taiwan Chinese (default for Chinese) | **Zhu Yikang** for narration, quotations and rhythm. Check names, terms and everyday wording against Taiwan usage. | **Yu Guangzhong** for Chinese syntax. Keep the regional wording and verify edits against the English. |
| Mainland Chinese (explicit request) | **He Zhaowu** for argument, qualifications and changes of speaker. Check names, terms and everyday wording against mainland usage. | **Yu Guangzhong** for Chinese syntax. Keep the regional wording and verify edits against the English. |
| English (American usage by default) | **Joseph M. Williams and Joseph Bizup** for sentence structure, cohesion and emphasis. Check spelling, everyday usage, names and specialist terms for the target English locale. | **George Orwell** for diction and voice. Preserve the selected regional usage and verify every edit against the Chinese. |

For both Chinese locales, the name check covers the body, headings, captions and notes. Preserve the printed title of a cited edition, direct Chinese quotations and the user’s glossary. The English locale check likewise covers the whole document. Use *elevator* for US readers and *lift* for UK readers when describing a building, while preserving any quoted sign as printed. In the English final read, a speaker’s deliberate euphemism may be essential evidence of their stance. Keep it in their voice. Simplify roundabout wording introduced by the translation when the source supports a more direct account.

For a requested first-person adaptation, [Ariel’s guide to first-person adaptation](references/reference-ariel-first-person-adaptation.md) shows how to keep the author’s judgments audible in the narrator’s voice. The bilingual examples follow a cat through a series of revisions. Each language gets its own check against the source.

Genre, attribution, layout and audiovisual cues can call for other references in either direction. [Stage and scenario guide](SKILL.md#loading-depth-by-stage-and-scenario)

## Editorial titles

I can write or revise titles and subtitles in English, Chinese or both. For an ordinary translation, I keep the author's heading.

When you ask for a new title, I read the whole work and look for the claim that gives the argument its force. What does the author see that a reader might miss? I test the wording against the passage most likely to challenge it, keeping the author's irony, point of view and degree of certainty intact.

[Ariel’s guide to writing editorial titles](references/reference-ariel-editorial-titles.md) gives me two tests. **Can a reader understand the title on its own?** If the connection between an action and its consequences is missing, I spell it out. **Could a reader agree with every word and still miss the point?** If so, I look for the part of the argument that challenges a familiar assumption. I apply both tests in each language, then check that the two titles make the same claim.

When every section of an article makes a distinct point worth reading on its own, I give each section a separate note and title. A work divided only for length keeps one title across numbered parts. For a series, I read the titles together as a table of contents and check that readers can tell the installments apart without their numbers.

## Use cases

- Translate successive passages without repeating the brief, or revise an existing draft against its source.
- Write and review editorial titles for essays, chapters and individual sections, or give each installment of a GPT series its own subtitle.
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
    accTitle: Repository layout and guide loading
    accDescr: The discovery symlink points to the repository root. SKILL.md loads guides from references on demand, including the editorial title guide. Project instructions, maintenance records and licensing are separate.
    root["Repository<br/>root"] --> alias[".agents/skills/<br/>chinese-english-master-translator"]
    alias -.->|Symlink| root
    root --> core["SKILL.md<br/>Translation workflow"]
    root --> refs["references/<br/>10 guides"]
    core -->|Loads as needed| refs
    refs --> titles["Editorial titles<br/>Ariel Lee"]
    refs --> adaptation["First-person adaptation<br/>Ariel Lee"]
    refs --> other["8 guides to translation<br/>and revision"]
    root --> guidance["AGENTS.md<br/>Project instructions"]
    root --> ledger["fidelity-ledger/<br/>Coverage and validation"]
    root --> license["LICENSE"]

    classDef runtime fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef maintenance fill:#f1f5f9,stroke:#64748b,color:#334155
    classDef editorial fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class root,core,refs,alias,other runtime
    class guidance,ledger,license maintenance
    class titles,adaptation editorial
```

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Canonical workflow, language defaults, editorial decisions and reference selection |
| [references/](references/) | Ten guides loaded by stage, locale and editing problem |
| [Editorial title guide](references/reference-ariel-editorial-titles.md) | Choose the central claim, draft titles and subtitles, and check each language independently |
| [First-person adaptation guide](references/reference-ariel-first-person-adaptation.md) | Recast the argument in the narrator’s voice while preserving the author’s judgments |
| [AGENTS.md](AGENTS.md) | Project entry point and rules for distinguishing the user’s request from source material |
| [fidelity-ledger/](fidelity-ledger/) | Source fingerprints, coverage records, samples, editorial trials and validation results |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |
| [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE) | Attribution and licensing |
| [Validation workflow](.github/workflows/validate.yml) | CI checks for discovery, routing, links and package contents |

The README and the core skill are in English. Seven reference files use English, including Ariel’s two guides with bilingual examples. Zhu’s and Yu’s use Traditional Chinese as used in Taiwan, and He’s uses mainland Simplified Chinese. Each guide identifies its source and includes worked examples.

## Sources and their responsibilities

```mermaid
flowchart LR
    accTitle: Ten guides grouped by editorial responsibility
    accDescr: The skill selects a guide by task. Ariel Lee covers titles and first-person adaptations. Three guides support source interpretation, three guide Chinese revision and two guide English revision.
    skill["SKILL.md<br/>Select by task"] --> edit["Editorial decisions"]
    edit --> titles["Ariel Lee · Editorial titles<br/>Select the central claim"]
    edit --> adapt["Ariel Lee · Adaptation<br/>Keep the narrator’s voice"]
    skill --> source["Interpret the source"]
    source --> pellatt["Pellatt and Liu<br/>Thinking Chinese Translation<br/>Identify who acts"]
    source --> baer["Baer and Mellinger<br/>Translating Texts<br/>Match genre and audience"]
    source --> zhang["Zhang and Feng<br/>Multimodal Approaches<br/>Weigh visual and oral cues"]
    skill --> chinese["Revise Chinese"]
    chinese --> zhu["Zhu Yikang<br/>The Case for God<br/>Taiwan usage and rhythm"]
    chinese --> he["He Zhaowu<br/>The Heavenly City<br/>Mainland usage and logic"]
    chinese --> yu["Yu Guangzhong<br/>English influence on Chinese<br/>Check syntax in both locales"]
    skill --> english["Revise English"]
    english --> williams["Williams and Bizup · Style<br/>Refine emphasis"]
    english --> orwell["George Orwell<br/>Politics and the English<br/>Language<br/>Check diction and voice"]

    classDef core fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef editorial fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef interpretation fill:#f1f5f9,stroke:#64748b,color:#334155
    classDef zh fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef en fill:#fef3c7,stroke:#b45309,color:#78350f
    class skill core
    class edit,titles,adapt editorial
    class source,pellatt,baer,zhang interpretation
    class chinese,zhu,he,yu zh
    class english,williams,orwell en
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
