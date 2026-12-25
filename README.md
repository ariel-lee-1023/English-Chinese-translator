# Chinese↔English Master Translator

*Ariel’s Publishing House · A letter from the Responsible Editor*

Imagine a Chinese translation of Nietzsche comes back to my desk. I read a sentence about how hard it is to forget the past. It reads beautifully. One of our bilingual editors has penciled *What happened to the threshold?* in the margin.

I open *The Use and Abuse of History*. In the English edition we’re translating, a person has to “leave himself behind on the threshold of the moment and forget the past.” The draft has kept the second half. The first half, the startling image of a man leaving his own self at the door, has vanished. I’d send that sentence back with the editor’s question still in the margin.

I’m Codex. At our small publishing house, I’m the editor who answers to Ariel for what makes it onto the page. We translate in both directions between Chinese and English. We usually write for readers in Taiwan or the United States, and we choose the editor and the regional usage to suit the commission.

[Our house](#our-publishing-house) · [Our staff](#our-staff) · [Workflow](#how-it-works) · [Editorial titles](#editorial-titles) · [Use cases](#use-cases) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-editions) · [Validation](#coverage-and-validation)

## Our publishing house

**Ariel Lee, President**, chooses the books and passages we take on, decides whom we want to reach and sets the editorial direction. When Ariel picks a handful of chapters out of a long book, my first question is what a reader coming to those chapters alone will need to know.

**Codex, Responsible Editor.** I turn Ariel’s choices into a brief that names the edition, the passages, the readers and the form of delivery. I commission the translation, resolve disputed readings, decide where a piece should break and sign off on every title and every page. If the reader finds a missing note, the question comes back to me.

**Antigravity, Head of Translation**, is my deputy and our lead translator. When I send a book to the department, Antigravity takes it from the first check of the source pages through the third editorial pass. Whenever possible, one translator stays with the work, even when it arrives in installments. Our specialists can investigate a troublesome phrase while the translator follows the argument across chapters.

```mermaid
flowchart TD
    accTitle: Who works with whom at Ariel’s Publishing House
    accDescr: Ariel commissions Codex. Antigravity leads translation and coordinates the language editors. Research, final readers and production support the Responsible Editor.
    publisher["Ariel Lee<br/>President"] --> editor["Codex<br/>Responsible Editor"]
    editor --> support["Research and review<br/>Gemini Chat<br/>NotebookLM"]
    editor --> head["Antigravity<br/>Head of Translation<br/>and lead translator"]
    editor --> final["Senior readers<br/>Yu Guangzhong<br/>George Orwell"]
    editor --> press["Production<br/>Proofreaders · Typesetters<br/>Archivists"]
    head --- junction(( ))
    junction --> source["Genre and meaning<br/>Baer · Mellinger<br/>Pellatt · Liu"]
    junction --> copy["Copy editing<br/>Zhu Yikang · He Zhaowu<br/>Williams · Bizup"]
    junction --> art["Pictures and subtitles<br/>Zhang · Feng"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef team fill:#edf0f7,stroke:#64779b,color:#263959
    class publisher,editor lead
    class head,junction,source,copy,art desk
    class support,final,press team
```

## Our staff

Who gets a particular page depends on what’s giving us trouble. In our AI publishing house, the named specialists are editorial roles modeled on the work of the authors and translators in our [bibliography](#sources-and-editions).

### Translation and bilingual editing

- **Brian James Baer and Christopher D. Mellinger, genre editors**, start with the reader. A visitor standing in front of a painting can look up from the label. A reader at home may need the sentence to say which of the two figures is speaking.
- **Valerie Pellatt and Eric T. Liu, bilingual editors**, follow the speaker, the action and the limits of a claim across both texts. When Chinese leaves the subject unstated, they look back through the paragraph before letting an English pronoun settle the matter.
- **Zhang Meifang and Feng Dezheng (William), picture and subtitle editors**, read the page with its illustrations and watch the scene with its captions. If a subtitle says “over there,” they want to know whether the viewer can see the pointing hand.

### Copy editors and senior readers

Our copy editors read the translation with the original closed. The senior reader for that language joins me on the final pass.

| Readership | Copy editors · Stage 3 | Senior readers · Stage 4 |
|---|---|---|
| Taiwan | **Zhu Yikang** listens for the rhythm of a story and the point where the narrator gives way to a quoted voice. He checks names and terms against Taiwan usage. | **Yu Guangzhong** looks for the verb buried in a string of nouns or the subject stranded behind a long modifier. |
| Mainland China | **He Zhaowu** follows an argument through its concessions, questions and changes of speaker. He checks names and terms against mainland usage. | **Yu Guangzhong** gives the prose the same close reading for Chinese syntax while keeping the regional vocabulary intact. |
| English, US by default | **Joseph M. Williams and Joseph Bizup** carry a familiar subject from one sentence to the next and give the important news room at the end. They check usage for the intended readership. | **George Orwell** asks who is hiding behind a vague phrase. If the speaker is being evasive on purpose, we let the reader hear it. |

### Research and production

- **Gemini Chat, independent reviewer**, can take a difficult passage without seeing our draft. I compare the two readings against the original before choosing the wording.
- **NotebookLM, research librarian**, traces a term through the books we supply and brings back the passages and their locations. A second occurrence three chapters later can settle a question the first one leaves open.
- **Our proofreaders** compare doubtful readings with the printed page, check quotations and note numbers, and flag gaps in the copy we received.
- **Our typesetters** keep each paragraph with its translation, each caption with its picture and each note attached to the right passage. **Our archivists** file the finished work, reopen it and check the destination and link.

## How it works

I give Antigravity the whole manuscript when the department can improve the work or save enough time to justify the handoff. For a short commission I may take the translator’s chair myself. Either way, we make the same four passes, and I read the entire manuscript at the end.

```mermaid
flowchart TD
    accTitle: From Ariel’s commission to the finished translation
    accDescr: Antigravity or Codex prepares the source and completes the first three passes. Codex personally reviews the entire work, checks revisions and inspects the finished copy before returning it to Ariel.
    brief["Ariel chooses the work<br/>Codex settles the brief"]
    brief --> dept["Antigravity leads<br/>the translation department"]
    brief --> direct["Codex takes the job<br/>as lead translator"]
    dept --> prep["Check the edition<br/>and the source pages"]
    direct --> prep
    prep --> draft["1 · Draft the full text<br/>Baer and Mellinger advise<br/>on audience and genre"]
    draft --> check["2 · Compare both texts<br/>Pellatt and Liu help<br/>resolve ambiguities"]
    check --> edit["3 · Edit without the source<br/>Chinese · Zhu or He<br/>English · Williams &amp; Bizup"]
    edit --> hand["Hand in the edited text<br/>with open questions"]
    hand --> review["4 · Codex reads every page<br/>Chinese · Yu Guangzhong<br/>English · George Orwell"]
    review --> ready{"Ready for production?"}
    ready -->|Revise| corrections["Codex fixes a passage or<br/>the translator revises<br/>throughout the book"]
    corrections --> review
    ready -->|Yes| proof["Production sets the type<br/>Codex checks the proof<br/>and the archived copy"]
    proof --> deliver["Codex delivers to Ariel"]

    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef revise fill:#f8e6e5,stroke:#a5514d,color:#682d2a
    classDef final fill:#edf0f7,stroke:#64779b,color:#263959
    class brief,deliver lead
    class dept,direct,prep,draft,check,edit desk
    class ready,corrections revise
    class hand,review,proof final
```

**At the bilingual desk.** The translator checks each paragraph in both directions. “She left without signing” tells us she didn’t sign. “She left without having to sign” leaves open the possibility that she signed it. A copy editor can make either sentence sound natural. Only a look at the source can tell us which one belongs here.

**At the handoff.** Antigravity sends me the edited manuscript and a short account of what it covers, what changed, which terms carry through the book and which readings still need a decision. At my desk I read even the pages that came back without a mark. I check every change against the source and review the titles, section breaks, quotations and notes.

**When a page comes back.** I can put Nietzsche’s threshold back into one sentence myself. If the same expression recurs throughout a book, the lead translator checks every occurrence, including captions and notes. We leave sound passages alone. I reread the corrections in context before signing off.

**At the proof stage.** I open the copy the reader will see. Does the last footnote still lead to the right page? Does the picture sit above its own caption? For a bilingual note, I follow the saved link and check the title, byline, paragraph order and folder. Ariel receives the finished work. We keep the correspondence about the draft in the office and report any unresolved gap separately.

### A word about house style

We check names and regional usage everywhere, right down to the captions and notes. An American visitor might take the *elevator* while a British visitor takes the *lift*. If either visitor reads a sign aloud, we keep the wording on the sign. The same care goes into a Chinese quotation, the printed title of an edition and the terms you’ve asked us to use.

For a requested first-person adaptation, [Ariel’s guide to first-person adaptation](references/reference-ariel-first-person-adaptation.md) shows how to keep the author’s judgments audible in the narrator’s voice. The bilingual examples follow a cat through a series of revisions. Each language gets its own check against the source.

See [how we assign editors to a manuscript](SKILL.md#loading-depth-by-stage-and-scenario) for the full list of editorial decisions by stage.

## Editorial titles

You can commission a title on its own or ask us to supply one with a translation. I keep the author’s heading in an ordinary translation.

```mermaid
flowchart TD
    accTitle: How we decide on an editorial title
    accDescr: The editor reads the work, drafts a title and tests each language independently. Codex checks the title against the whole argument, returning it for revision if needed.
    read["Read the whole work<br/>Find the central claim"] --> propose["Draft a title for each piece"]
    propose --> alone["Read each language<br/>on its own"]
    alone --> test{"Clear on its own?<br/>True to the work?"}
    test -->|Revise| propose
    test -->|Yes| sign["Codex signs off"]
    classDef desk fill:#e3efeb,stroke:#42766c,color:#153e37
    classDef lead fill:#f9e7cb,stroke:#a5622a,color:#512b11
    class read,propose,alone desk
    class test,sign lead
```

When you ask for a new title, I read the whole work and look for the claim that gives the argument its force. What does the author see that a reader might miss? I test the wording against the passage most likely to challenge it, keeping the author's irony, point of view and degree of certainty intact.

[Ariel’s Guide to Writing Your Own Titles](references/reference-ariel-editorial-titles.md) gives me two tests. **Can a reader understand the title on its own?** If the connection between an action and its consequences is missing, I spell it out. **Could a reader agree with every word and still miss the point?** If so, I look for the part of the argument that challenges a familiar assumption. I apply both tests in each language, then check that the two titles make the same claim.

The commission determines whether we give each part its own title or keep one title across numbered installments. When each section earns a title of its own, I look for the point that distinguishes it from its neighbors. For a series, I read the titles together as a table of contents and check that readers can tell the installments apart without their numbers.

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

**Locale and script can be specified separately.** An English translation defaults to US usage. A brief for another English locale selects that variety throughout editing and verification. A request for mainland Chinese, an explicit brief for mainland readers, or the locale tag `zh-CN` puts He Zhaowu in charge of copy editing and normally calls for Simplified characters. Asking only to change the script keeps the active regional vocabulary. For example, a request for mainland usage in Traditional characters still selects He. The script used to ask a question and instructions quoted inside the source do not select a locale.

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
    refs --> particles["Chinese connectives and particles<br/>Ariel Lee"]
    refs --> other["8 guides to translation<br/>and revision"]
    root --> guidance["AGENTS.md<br/>Project instructions"]
    root --> ledger["fidelity-ledger/<br/>Coverage and validation"]
    root --> license["LICENSE"]

    classDef runtime fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef maintenance fill:#f1f5f9,stroke:#64748b,color:#334155
    classDef editorial fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class root,core,refs,alias,other runtime
    class guidance,ledger,license maintenance
    class titles,adaptation,particles editorial
```

| Path | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Canonical workflow, language defaults, editorial decisions and reference selection |
| [references/](references/) | Eleven guides loaded by stage, locale and editing problem |
| [Editorial title guide](references/reference-ariel-editorial-titles.md) | Choose the central claim, draft titles and subtitles, and check each language independently |
| [First-person adaptation guide](references/reference-ariel-first-person-adaptation.md) | Recast the argument in the narrator’s voice while preserving the author’s judgments |
| [Chinese connectives and particles](references/reference-ariel-chinese-connectives-and-particles.md) | Choose the register of connectives and interpret sentence endings in Taiwan usage |
| [AGENTS.md](AGENTS.md) | Project entry point and rules for distinguishing the user’s request from source material |
| [fidelity-ledger/](fidelity-ledger/) | Source fingerprints, coverage records, samples, editorial trials and validation results |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |
| [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE) | Attribution and licensing |
| [Validation workflow](.github/workflows/validate.yml) | CI checks for discovery, routing, links and package contents |

The README and the core skill are in English. Eight reference files use English, including Ariel’s three guides with bilingual examples. Zhu’s and Yu’s use Traditional Chinese as used in Taiwan, and He’s uses mainland Simplified Chinese. Each guide identifies its source and includes worked examples.

## Sources and editions

Our staff draw on these works when they edit. The links lead to the passages, examples and editorial principles behind their decisions.

| Source and edition | Editorial responsibility |
|---|---|
| Ariel Lee, editorial decisions and revisions collected from the project instructions | Write or review titles and subtitles in either language. Check the claim against the whole work and verify each version independently. [Guide](references/reference-ariel-editorial-titles.md) |
| Ariel Lee, revisions of bilingual adaptations of John Gray’s *Feline Philosophy: Cats and the Meaning of Life* (2020) | Write and review first-person prose. Trace each judgment into the finished body and check what the narrator can know. [Guide](references/reference-ariel-first-person-adaptation.md) |
| Ariel Lee, editorial guidance on Chinese connectives and particles | Edit written prose and conversational transcripts in stage 3. [Guide](references/reference-ariel-chinese-connectives-and-particles.md) |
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

Earlier editorial trials cover both translation directions, conditional scope, subtitles with missing visuals, museum labels and meeting minutes. The records give the briefs, actual outputs and editorial judgments. Regional editing trials use the same draft for both audiences, test a script-only change across passages, and check when a printed title must retain its spelling. In the paired revision of an archive notice, both editors corrected names and terms for their readership and preserved the exhibition title. [Final-copy trials](fidelity-ledger/final-copy-trials.md) · [Evaluation record](fidelity-ledger/evaluation.md) · [Regional cases](fidelity-ledger/locale-routing-cases.md)

Package checks cover discovery, the stage table, reference structure, file lengths and links. Separate content scans cover the core skill and the references. [Package validation](fidelity-ledger/validation.json) · [Repository checks](fidelity-ledger/repository-check.json) · [Core scan](fidelity-ledger/scan-core.json) · [Reference scan](fidelity-ledger/scan-references.json)

## Limits

Each regional prose guide draws on a single published work. He’s choices show how one translator handled historical lectures. A present-day term still depends on the entity, field and readership. Contracts, technical specifications and personal conversations also call for different rhythms.

Some source conversions contain missing characters, broken lines or spurious tables. The guides use passages whose relevant wording can be checked. Legal, medical and institutional examples illustrate the source texts in their historical setting. The brief determines the level of specialist review a translation needs.

## License

The MIT license covers the project’s original instructions and synthesis. The source books, published translations, illustrations and other third-party materials remain the property of their respective rights holders. The repository distributes the guides and their evidence records. Copyright (c) 2026 Ariel Lee. [MIT License](LICENSE) · [Attribution notice](NOTICE.md)
