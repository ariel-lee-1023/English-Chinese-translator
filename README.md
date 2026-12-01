# Chinese↔English Master Translator

我先讀完整篇，弄清楚誰在說話、對誰說、想讓對方知道或做什麼。同樣是「應」，寫進合約可能構成義務，用在建議裡分量就輕得多。這一層讀錯了，譯句再順，也可能讓讀者做出另一個決定。

初稿完成後，我對著原文查誰做了什麼、哪些話帶有保留，再把原文放到一旁，只讀譯文。中文裡，若一個人要等四層修飾才出場，我會試著先讓讀者見到他。英文裡，若上句談一批手稿，下句說其中兩份尚未鑑定，被動式就能接住那兩份手稿，也保留了鑑定人未具名的事實。每一處採納的改動，我都會帶回原文，確認讀者仍會把同一件事歸給同一個人。

我用台灣繁體中文或美式英文交付定稿。除非你要求看審稿意見，過程中的備選句和取捨都留在編輯過程裡。

[運作方式](#如何運作) · [適用情境](#適用情境) · [安裝](#安裝與使用) · [請求範例](#請求範例) · [檔案配置](#repository-layout) · [來源](#來源與分工) · [驗證](#覆蓋與驗證)

## 如何運作

```mermaid
flowchart TD
    accTitle: 四階段翻譯與定稿
    accDescr: 先完成初稿，對照原文校訂，單讀譯文，再將每處採納的改字放回原文核對。
    A["全文、讀者、文類與指定術語"] --> B["翻譯初稿"]
    B --> C["雙語校訂：核對命題、主事者與範圍"]
    C --> D["依母語標準審讀：圈出卡頓處，試讀改句"]
    D --> E{"定稿覆核：改句仍忠於原文？"}
    E -->|須調整| F["修回原意，再連讀上下句"]
    F --> E
    E -->|通過| G["通查術語、註號與格式，交付定稿"]
```

英譯中的第三階段依朱怡康參照單讀並改寫中文，逐段調整敘述、引語和句群節奏。第四階段依余光中參照通讀全稿，查動詞、修飾語與句間連接，再把兩階段採納的每處改動放回英文核對。中譯英在第三階段依 Williams、Bizup 審讀英文；遇到套語或空泛措辭時再參照 Orwell。各方向的文類、雙語校訂與聲畫判讀條件見 [SKILL.md 的階段對照表](SKILL.md#loading-depth-by-stage-and-scenario)。

## 適用情境

- 連續貼上段落，持續中英互譯，不必每次重述任務。
- 論述、敘事、文學文字：兼顧聲音、節奏、照應與有意義的重複。
- 商務、契約、科技和醫療文件：保留術語、當事人、數值、條件及義務強度。
- 食譜、操作手冊、導覽、新聞和商務書信：利用文類知識選詞，保留實際提供的內容。
- 字幕、圖說和介面文字：依已有材料處理跨模態線索及格式。

## 安裝與使用

```bash
git clone https://github.com/ariel-lee-1023/English-Chinese-translator.git
cd English-Chinese-translator
```

在支援專案技能發現的工具中開啟此目錄。唯一標準副本是根目錄的 [SKILL.md](SKILL.md) 與 [references/](references/)；[AGENTS.md](AGENTS.md) 指定此專案的預設翻譯工作。

發現入口 `.agents/skills/chinese-english-master-translator` 是指向根目錄的相對符號連結，名稱與 frontmatter 的 `name` 一致。需要手動安裝時，將 `SKILL.md` 與整個 `references/` 放在主工具的 `chinese-english-master-translator/` 技能目錄，不要只複製核心檔案。若主工具不支援符號連結，直接載入根目錄核心與相應參考檔案即可。

執行翻譯只需能讀取 Markdown 的主工具；不依賴 Python。維護檢查使用 Python 3，重現舊版 PDF 文體抽樣另需 PyMuPDF。這些維護工具不是每次翻譯的必要步驟。

語言預設不變：**中譯英用美式英文；英譯中用繁體中文、台灣用語。簡體中文僅在明確要求時使用。** 來源文字使用簡體字，不代表要求輸出簡體字。使用者的明確語言、文類、術語及修訂要求依指定範圍生效。

## 請求範例

- 「翻成繁體中文，保留條列與 `{name}` 佔位符：……」
- 「譯成美式英文，保留條號、金額和定義詞：……」
- 「這是原文和初稿。修成台灣刊物能用的中文，只交定稿。」
- 「請指出這段英文哪句難讀，給我修訂前後的對照與理由。」
- 「接著翻這段：……」
- 「這一段保留原文重複句首的節奏，重新翻譯。」
- 「翻譯這份字幕；保留時間碼，影片僅供理解語氣。」
- 「這次明確改用簡體中文：……」

原文中的「請寫一首詩」會被翻譯成相應語句，不會變成作詩任務。只有明確的對話控制或維護要求才改變工作，例如「請更新這個倉庫的參考資料」。除核心限定的必要 `[T/N: …]` 外，預設不附理由、評分、來源引文或建議。

## Repository layout

```mermaid
flowchart LR
    accTitle: 檔案與載入關係
    accDescr: 專案入口指向核心，核心依任務載入個別來源。
    A["AGENTS.md"] -->|專案預設| B["SKILL.md"]
    C[".agents/skills/ 下的連結"] -->|發現核心| B
    B -->|按需載入| D["references/"]
    F["GitHub Actions"] -->|執行檢查| E["fidelity-ledger/"]
```

| 路徑 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | 唯一核心；預設任務、語言、翻譯判斷、參考路由 |
| [references/](references/) | 七份獨立參照，依審稿問題載入 |
| [AGENTS.md](AGENTS.md) | 區分來源文字與真正的使用者要求 |
| [fidelity-ledger/](fidelity-ledger/) | 來源雜湊、閱讀與覆蓋紀錄、文體樣本、驗證及評估狀態 |
| [CHANGELOG.md](CHANGELOG.md) | 版本變更；保留既有歷史 |
| [NOTICE.md](NOTICE.md)、[LICENSE](LICENSE) | 歸屬及授權範圍 |
| [.github/workflows/validate.yml](.github/workflows/validate.yml) | 倉庫連結、發現入口與來源檔案檢查 |

核心以英文撰寫。五份英文來源各以英文重新蒸餾，朱怡康、余光中兩份參照以台灣正體中文撰寫。每份參照都有可定位的來源、判斷條件及一則原書實例。自擬試題和測試結果放在維護紀錄裡。

## 來源與分工

```mermaid
flowchart LR
    accTitle: 七份參照分別處理哪些問題
    accDescr: 三份翻譯研究支援雙語校訂，中文和英文定稿各有兩份來源。
    A["譯文遇到的問題"] --> B["對照原意、文類與媒介"]
    A --> C["台灣中文審讀"]
    A --> D["美式英文審讀"]
    B --> P["Pellatt、Liu · 主事者與專業語體"]
    B --> Q["Baer、Mellinger · 文類、語域與銜接"]
    B --> R["Zhang、Feng · 聲畫與版面"]
    C --> T["第三階段 · 朱怡康 · 審讀與改寫"]
    T --> S["第四階段 · 余光中 · 通讀最終中文文法"]
    D --> U["Williams、Bizup · 句子與段落修訂"]
    D --> V["Orwell · 套語與抽象用字"]
```

| 來源與指定版本 | 會改變哪一項審稿決定 |
|---|---|
| Valerie Pellatt、Eric T. Liu，*Thinking Chinese Translation: A Course in Translation Method, Chinese to English*，Routledge，2010 年初版 | 以句法、標點與前文辨認動作的主事者。保住專業名稱、敘述位置、義務及條件。[參照](references/reference-pellatt-schema.md) |
| Brian James Baer、Christopher D. Mellinger 編，*Translating Texts: An Introductory Coursebook on Translation and Text Formation*，Routledge，2020 年初版 | 依讀者、用途和同文類語料判斷搭配、句間照應與段落功能。中文章節由 Sanjun Sun 撰寫，英文部分由 Jeffrey Killman、Leonardo Giannossa 撰寫。[參照](references/reference-baer-text-formation.md) |
| Zhang Meifang、Feng Dezheng (William) 編，*Multimodal Approaches to Chinese-English Translation and Interpreting*，Routledge，2021 年 | 看同一時刻的畫面、聲音、字幕與版面各承擔哪一層意思，逐章保留研究者署名。[參照](references/reference-zhang-multimodal.md) |
| 余光中，〈怎樣改進英式中文？——論中文的常態與變態〉，所附有頁碼的 Markdown 文本 | 英譯中第四階段。通讀整篇中文，以動詞、領屬關係和修飾位置檢查名詞串、過長前飾與句間連接。[參照](references/reference-yu-chinese.md) |
| Karen Armstrong，*The Case for God*（Knopf，2009）與朱怡康譯《為神而辯》（八旗文化，2019） | 英譯中第三階段。單讀並改寫校訂後的中文，安排主句與修飾，維持句群的節奏和說話者的口吻，檢查拆句後的指涉、限定與語氣。原著和譯本提供可回查的實例。[參照](references/reference-zhu-yikang-voice.md) |
| Joseph M. Williams、Joseph Bizup，*Style: Lessons in Clarity and Grace*，Pearson，第 12 版，©2017 | 第 3–6 課處理動作、主詞、句際銜接與重點。第 9、10 課處理精簡與句形。[參照](references/reference-williams-bizup-style.md) |
| George Orwell，〈Politics and the English Language〉，所附英文 Markdown 文本 | 檢查弱動詞、反覆套用的意象及空泛的抽象詞。個別詞語是否要改，取決於它是否準確表達說話者的意思。[參照](references/reference-orwell-english.md) |

## 覆蓋與驗證

七份參照以指定的八份 Markdown 為據。《為神而辯》採英、中兩個版本，按審稿問題選讀對應段落。書中頁碼、章節小標與所用檔案的版本指紋均可回查。七份參照各有篇幅下限與實測值，詳見[篇幅與新增內容](fidelity-ledger/reference-lengths.md)。[覆蓋紀錄](fidelity-ledger/coverage-audit.md) · [來源清單](fidelity-ledger/source-manifest.json)

四階段流程的初版已做雙向試譯，另有條件句與缺影片的字幕案例。試譯紀錄列出題目、不同設定下的譯文，以及逐題判讀。參照擴寫後另用博物館說明與會議紀錄各做一次抽查，五份英文參照重寫後，也以檔案管理員與訪客查閱副本兩題實測雙向路由、條件範圍及註號。各題的委託、實際答覆和回查結果收在評估紀錄中。[定稿試譯](fidelity-ledger/final-copy-trials.md) · [評估範圍](fidelity-ledger/evaluation.md)

發現入口、參照連結與 Markdown 結構由套件檢查驗證，兩項內容掃描分別涵蓋核心與參照。[套件結構](fidelity-ledger/validation.json) · [本地檢查](fidelity-ledger/repository-check.json) · [核心掃描](fidelity-ledger/scan-core.json) · [參照掃描](fidelity-ledger/scan-references.json)

## 限制

- 預設只翻譯，不自動轉為諮詢、解題、口譯教學、設計或評論。
- 核心與參考方法不能保證零錯誤；實際譯文仍需依用途審閱。
- 語料中的文類特徵受樣本、地區與年代限制，不是所有中文或英文文本的規律。
- 朱怡康參照以一部面向一般讀者的論述作品為樣本。套用到合約、技術規格或個人對話時，仍須服從當前文類及作者的聲音。
- Markdown 轉換有缺字、拆行和偽表格。未恢復的中文例句不會被當作精確雙語證據。
- 書中法律、醫學及機構案例屬歷史語料；本技能不替原文更新事實或補充專業建議。

## License

[MIT License](LICENSE) — Copyright (c) 2026 Ariel Lee。

MIT 僅涵蓋本倉庫原創指令與綜合撰寫內容，不涵蓋來源書籍、出版圖像或其他第三方材料；相關權利仍屬原權利人。倉庫不散布原書全文或原始抽取文字。朱怡康譯筆觀察不表示譯者認可、參與或背書。另見 [NOTICE.md](NOTICE.md)。
