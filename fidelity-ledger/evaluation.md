# 定稿審讀的評估

2026-12-01。實際委託同時涵蓋翻譯、拿到原文與草稿後的編修，以及明確索取審稿理由。逐題可查原始提交的譯文、判斷依據和仍須編輯的地方。[定稿試譯](final-copy-trials.md)

以上七題記錄的是擴寫前的參照。十月凍結的八題及受控三條件比較狀態保留在原處。這次的試譯使用不同委託及具名編輯判斷，獨立執行緒在各自的同一批次處理多題。[八題題組](acceptance-suite.json) · [歷史執行狀態](acceptance-status.json)

## 參照擴寫後的兩題抽查

另一個對話收到兩個新委託，分別依任務查讀擴寫後的五份參照。下列保留初次輸出及對照原文的判讀。這兩題用來看規則在實際句子上如何運作，沒有做盲評，也沒有重跑上一版七題的完整比較。

### 博物館說明（英譯中）

**委託**

> 請用自然的台灣中文翻譯下列博物館說明。只交定稿，保留註號。
> The catalog lists two dates. Although the curator doubts the earlier one, neither date has been independently verified.[3] The label was changed after the exhibition opened.

**實際交付**

> 圖錄列出兩個日期。策展人雖然對較早的日期存疑，但兩個日期都還沒經過獨立查證。[3] 展品說明牌在展覽開幕後改過。

否定涵蓋兩個日期，懷疑只落在較早者。句中未指定查證人或更換說明牌的人。[3] 仍接在查證狀態之後。

查讀段落包括[時間與受事焦點可以保留，不必逐項仿造語形](../references/reference-yu-chinese.md)、[第一章〈宗教人〉｜從眼前所見到考古推測](../references/reference-zhu-yikang-voice.md)。

### 會議紀錄（中譯英）

**委託**

> 請將會議紀錄的初稿修成美式英文，先簡短交代兩個影響讀者理解的改法，再給定稿。
> 原文：複查只涵蓋第二批樣本。這批樣本可能來自同一地點，但採集地點仍未確認。
> 英譯初稿：The carrying out of a reexamination was conducted on both batches. The second batch came from the same place, and the researchers have not yet confirmed it.

**實際交付**

> 1. 初稿的 both batches 擴大了複查範圍。改用 reexamined 作動詞，直接寫明只複查了第二批樣本。
> 2. 樣本來自同一地點仍是推測。用 may 保留這一點，再明說尚待確認的是採集地點，並刪去原文未提到的研究人員。
>
> Only the second batch of samples was reexamined. Those samples may all have come from the same site, but the collection site remains unconfirmed.

把 both batches 的範圍修回第二批，為採集地點保留推測和未確認狀態。兩句均未添加採集者或查證者。

查讀段落包括[1　理解原文時，哪些推論可以寫進譯文](../references/reference-pellatt-schema.md)、[第 3 課　Actions／第 5 課　Cohesion and Coherence](../references/reference-williams-bizup-style.md)、[Operators or verbal false limbs：主句有動詞，動作卻不在動詞裡](../references/reference-orwell-english.md)。

---

## Evaluation status — 2026-10-30

### What was actually checked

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

### Behavioral acceptance: unrun

[acceptance-suite.json](acceptance-suite.json) freezes eight tasks across development/final groups, covering application, inapplicability, disagreement and unsupported inference. It was prepared after inspecting the legacy references and metadata but before new semantic source reading. There was no previous suite or result record in the destination.

No user-selected model endpoint/settings were available for the metatool's controlled fresh-context baseline/core/core+references comparison. No model requests were sent, no invented answers or grades were written, and the final partition has not been run. The suite author has necessarily seen its cases; it is not an external blind benchmark. There is no claim of measured quality improvement or regression freedom.

To complete behavioral acceptance later, use identical model/settings and tool policy in fresh contexts; save actual responses and retrieved reference paths; grade after prediction; preserve all failures and compare the three conditions. Use development cases for changes and reserve final groups for one independent run. The suite includes repository-audit controls in addition to ordinary translation so the source/instruction boundary is exercised.

### Structural evidence

`validation.json` records the actual published-repository validator result; `repository-check.json` checks relative links, four references, canonical discovery and raw-file exclusion. `scan-core.json` and `scan-references.json` scan runtime files separately. The scanners are advisory and cannot guarantee absence of malicious source-derived instructions. `zhu-metrics.json` is real deterministic sample computation, not a language-model evaluation.

The destination keeps its pre-existing `.github/` CI architecture. Any validator compatibility correction is documented with the validation record; CI and maintainers' files are not added to the translation runtime loading table.
