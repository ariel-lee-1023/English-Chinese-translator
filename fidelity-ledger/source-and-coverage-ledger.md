# 定稿修訂的來源與取捨

2026-12-06。八份參照使用十份指定 Markdown。兩部中譯本各有一份英文對讀本，同一作品各算一份參照。此次增補的何兆武譯本用於明確指定中國大陸中文的英譯中定稿。以中文譯句為例，以英文核對所指、推理方向、陳述強度與話語歸屬。第三階段選擇哪位譯者、逐項核對內地通行名詞，出自本次委託。書內舊譯名、講者對聽眾的提議與歷史判斷各照段落身分處理。[何譯的版本與四講對讀](he-becker-evidence.md)

## 2026-12-01 四階段定稿修訂

七份參照使用八份指定 Markdown。《為神而辯》以英、中兩份檔案考察同一作品，英文原著的檔名、行數及 SHA-256 記在朱譯條目的 `comparison_text`。這次保留主事者、文類、聲畫線索等會改變譯句的材料，另依兩種目的語加入定稿判準。[來源清單](source-manifest.json) · [逐份審讀與定位](coverage-audit.md)

核心的四階段順序、以使用者指定語言交付、逐處復核和試譯判準屬於本專案的編輯決定。七份參照分別呈現各自來源的證據。書中的觀察、編者的實作與模型在試用時的實際輸出各有紀錄。

十月版本的來源雜湊收在清單的 `previous_snapshot`，該輪的閱讀行號、朱譯 PDF 抽樣與下方的歷史紀錄須配合當時的檔案使用。

---

## Source, scope and maintenance record

Date: 2026-10-30. Author of repository synthesis: Ariel Lee.

### Input identity

Four distinct books: three English translation-method volumes supplied as PDF plus Markdown derivatives, and one Taiwanese Traditional Chinese translation supplied as a vertical-layout PDF. Exact filenames, byte sizes and SHA-256 hashes are in [source-manifest.json](source-manifest.json). Raw books, extraction text and page images remain outside the repository.

The three method volumes are Pellatt & Liu (2010), Baer & Mellinger, eds. (2020), and Zhang & Feng, eds. (2021). Chinese sections in *Translating Texts* are by Sanjun Sun; English sections by Jeffrey Killman and Leonardo Giannossa. The newly recovered rhetorical-figures chapter is by Luo Tian (Kevin). Individual edited-volume chapters are not attributed wholesale to the editors.

The Chinese edition's supplied filename says 「宗教命運」; the rendered colophon, PDF p. 819, says 《為神而辯：一部科學改寫宗教走向的歷史》. PDF p. 820 dates the first edition to February 2019. The author's English copyright is 2009. Native extraction corrupts some title punctuation; the rendered page governs the transcription.

### Intent and language

The user explicitly requested continued distillation and repo improvement while preserving default translation-only work and Traditional Chinese requirements. The existing bidirectional defaults remain: American English for C→E, Traditional Chinese with Taiwanese usage for E→C, Simplified Chinese only when explicitly requested. The predominance of English methodology books does not override this user choice. Maintenance instructions remain distinguishable from source passages.

### Architecture and existing work

Continue the destination's established root `SKILL.md`, four reference filenames, `CHANGELOG.md`, `NOTICE.md` and CI workflow. Add maintainer material under `fidelity-ledger/`; it is not in the runtime loading table. Rename the discovery alias to match the unchanged slug `chinese-english-master-translator`, retaining its `../..` target and one canonical runtime copy.

Baseline checkout: commit `15fcd1f`; branch `main`; origin `https://github.com/ariel-lee-1023/English-Chinese-translator.git`. At inspection, `AGENTS.md` was an existing untracked file. Its full contents are preserved; an authorship/maintenance section is appended. No raw source files or unrelated authoring-tool changes are part of the destination commit.

The existing repository was copied to the configured staging directory for validation, then integrated file-by-file into the original checkout. The `.git` directory and remote history are preserved. This is maintenance of an existing destination, not a new nested library.

### Fidelity distinctions

1. Source-supported methods carry chapter/section locators in the updated portions of references.
2. The core's no-invention, formatting, output and locale controls reflect the user's established translation task; they are not falsely attributed as universal agreement among the authors.
3. Descriptive case studies of editorial intervention do not authorize the agent to edit images, add missing facts or introduce political positioning.
4. The 朱怡康 reference is Chinese-side observation. This run does not have an aligned English original. The previous 175,000-character statistics lack supplied code and a selection manifest; they are superseded as runtime evidence by a reproducible but much smaller sample, not declared disproven.
5. Historical law, medical examples, institutions and promotional cases are translation material. No current professional advice is inferred from them.

### Evidence and limits

See [coverage-audit.md](coverage-audit.md), [reading-ledger.json](reading-ledger.json), [reading-report.json](reading-report.json), [zhu-metrics.json](zhu-metrics.json) and [evaluation.md](evaluation.md). Reading tokens are estimates, not provider usage. Page sampling and source-span logs are not evidence of exhaustive reading. Existing unmodified summaries are retained where this run found no reason to change them; the audit marks what was newly verified.
