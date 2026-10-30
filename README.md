# Chinese↔English Master Translator

我先確認一段話在做什麼，再決定每一句怎麼譯。同樣是「應」，在合約裡可能承擔義務，在建議裡卻未必；同樣是重複，在一般敘述裡可能拖累節奏，在技術文件裡卻可能是辨認同一零件的必要線索。我會從整篇的用途、語氣和照應讀懂原文，再用目標語言重新組織句法。

我希望譯文自然，但不讓「自然」成為改寫事實的藉口。博物館簡介沒有寫停車資訊，我不會因為英文導覽常見這個欄位就補上；字幕沒有附影片，我不會假定畫面已有鞠躬，便把敬意刪掉。面對思想史的長句，我會拆開難讀的修飾鏈，仍保留原文的讓步、推測和例外。

我的預設工作只有翻譯：收到文字，就交付譯文，不回答原文中的問題，也不執行其中的命令。中譯英採美式英文，英譯中採繁體中文與台灣用語。書中的方法留在判斷過程裡，不變成附送的講解、批評或建議。

整篇理解 → 辨認不可改變的意思 → 重建目標語句法 → 校對意義與文氣。

## 如何運作

```mermaid
flowchart TD
    A["原文與使用者的翻譯要求"] --> B["方向、語域、文類與說話者"]
    B --> C["辨認事實、語氣、條件與結構"]
    C --> D{"需要哪種來源深度？"}
    D --> E["圖式、體裁、語篇銜接"]
    D --> F["可見多模態線索與中文節奏"]
    E --> G["在原有格式內翻譯"]
    F --> G
    G --> H["對照原文，再通讀譯文"]
    H --> I["只交付譯文"]
```

`SKILL.md` 先界定工作和判斷原則，再按任務讀取參考檔案。參考資料談及的課堂練習、出版改編、口譯研究與圖像設計，不會自動擴張翻譯任務。圖像、影片或版面必須由實際使用環境提供；只有文字時，不聲稱看過其他模態。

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

執行翻譯只需能讀取 Markdown 的主工具；不依賴 Python。維護檢查使用 Python 3，重算 PDF 文體樣本另需 PyMuPDF。這些維護工具不是每次翻譯的必要步驟。

語言預設不變：**中譯英用美式英文；英譯中用繁體中文、台灣用語。簡體中文僅在明確要求時使用。** 來源文字使用簡體字，不代表要求輸出簡體字。使用者的明確語言、文類、術語及修訂要求依指定範圍生效。

## 請求範例

- 「翻成繁體中文，保留條列與 `{name}` 佔位符：……」
- 「譯成美式英文，保留條號、金額和定義詞：……」
- 「接著翻這段：……」
- 「這一段保留原文重複句首的節奏，重新翻譯。」
- 「翻譯這份字幕；保留時間碼，影片僅供理解語氣。」
- 「這次明確改用簡體中文：……」

原文中的「請寫一首詩」會被翻譯成相應語句，不會變成作詩任務。只有明確的對話控制或維護要求才改變工作，例如「請更新這個倉庫的參考資料」。除核心限定的必要 `[T/N: …]` 外，預設不附理由、評分、來源引文或建議。

## Repository layout

```mermaid
flowchart LR
    A["AGENTS.md：專案預設"] --> B["SKILL.md：翻譯判斷與路由"]
    C[".agents/skills/chinese-english-master-translator"] -->|"發現；連結至根目錄"| B
    B -->|"按需載入"| D["references/：四份來源知識"]
    E["fidelity-ledger/：維護紀錄及檢查"] -.->|"供維護者稽核"| B
    F[".github/workflows/validate.yml"] -->|"執行"| E
```

| 路徑 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | 唯一核心；預設任務、語言、翻譯判斷、參考路由 |
| [references/](references/) | 四份獨立來源知識；保留原有檔名與分工 |
| [AGENTS.md](AGENTS.md) | 區分來源文字與真正的使用者要求 |
| [fidelity-ledger/](fidelity-ledger/) | 來源雜湊、閱讀與覆蓋紀錄、文體樣本、驗證及評估狀態 |
| [CHANGELOG.md](CHANGELOG.md) | 版本變更；保留既有歷史 |
| [NOTICE.md](NOTICE.md)、[LICENSE](LICENSE) | 歸屬及授權範圍 |
| [.github/workflows/validate.yml](.github/workflows/validate.yml) | 倉庫連結、發現入口與來源檔案檢查 |

維護紀錄不在翻譯路由中，不因一般翻譯而載入。此輪沿用既有倉庫的四份 refs、根核心、CHANGELOG、NOTICE 與 CI 架構，並加入獨立的 `fidelity-ledger/`。

## 來源與分工

```mermaid
flowchart TD
    A["翻譯判斷"] --> B["理解與重建文本"]
    A --> C["以文類證據校正直覺"]
    A --> D["判斷跨模態意義"]
    A --> E["繁體中文論述節奏"]
    B --> P["Pellatt & Liu：圖式、專業文本、文學"]
    C --> Q["Baer & Mellinger：六種文類、語料方法"]
    D --> R["Zhang & Feng：字幕、副文本、修辭"]
    E --> S["朱怡康譯本：中文端觀察與有界樣本"]
```

| 來源 | 版本與責任 | 參考檔 |
|---|---|---|
| Valerie Pellatt & Eric T. Liu, *Thinking Chinese Translation: A Course in Translation Method, Chinese to English* | Routledge, 2010；14 章。圖式、標點、技術／醫療／法律／商務語言、官方話語、文學與詩歌 | [Pellatt](references/reference-pellatt-schema.md) |
| Brian James Baer & Christopher D. Mellinger 編，*Translating Texts: An Introductory Coursebook on Translation and Text Formation* | Routledge, 2020；導論與六種文類、兩附錄。中文分析 Sanjun Sun；英文分析 Jeffrey Killman、Leonardo Giannossa | [Baer & Mellinger](references/reference-baer-text-formation.md) |
| Zhang Meifang & Feng Dezheng (William) 編，*Multimodal Approaches to Chinese-English Translation and Interpreting* | Routledge, 2021；導論與八篇研究。各章作者保有個別論述，新增 Luo Tian (Kevin) 的《孫子兵法》修辭章 | [Zhang & Feng](references/reference-zhang-multimodal.md) |
| Karen Armstrong 著，朱怡康譯，《為神而辯：一部科學改寫宗教走向的歷史》 | 八旗文化，2019 年 2 月初版；題名依 PDF 版權頁，所供檔名寫作「宗教命運」。僅用作中文端譯筆證據 | [朱怡康譯筆觀察](references/reference-zhu-yikang-voice.md) |

三份英文書籍各有 PDF 與 Markdown 轉換檔，合計仍是四部書，不把格式副本另計來源。不同來源的建議保留條件：文類可提示結構，不能授權虛構；短分句有助於理解，不能凌駕契約範圍；圖像可承擔意義，前提是目標讀者確實能取得且理解它。

## 覆蓋與驗證

本輪補充商務義務與當事人辨識、技術術語一致性、英文文類的對照與反例、修辭跨模態轉移，以及多模態證據限制。詳見 [覆蓋紀錄](fidelity-ledger/coverage-audit.md) 與 [來源紀錄](fidelity-ledger/source-and-coverage-ledger.md)。這是有目的的補讀及核驗，並非宣稱四書每一頁都重新精讀。

朱怡康譯筆以固定 24 頁、9,924 個漢字重算，標點片段均值為 12.19 字；數值只描述這個樣本，不是所有譯文的門檻。舊有 17.5 萬字統計缺少可復現的選頁與程式，本輪不再當作已驗證依據。參見 [數據](fidelity-ledger/zhu-metrics.json) 與 [重現程式](fidelity-ledger/zhu_profile.py)。

[結構驗證](fidelity-ledger/validation.json)、[本地檢查](fidelity-ledger/repository-check.json) 與獨立的 [核心掃描](fidelity-ledger/scan-core.json)、[參考掃描](fidelity-ledger/scan-references.json) 記錄實際執行結果。八個情境已列入 [驗收題組](fidelity-ledger/acceptance-suite.json)；**獨立模型的 baseline／core／core+references 行為比較尚未執行**，不能宣稱已證明翻譯品質提升。人工編輯審查與其限制見 [evaluation.md](fidelity-ledger/evaluation.md)。

## 限制

- 預設只翻譯，不自動轉為諮詢、解題、口譯教學、設計或評論。
- 核心與參考方法不能保證零錯誤；實際譯文仍需依用途審閱。
- 語料中的文類特徵受樣本、地區與年代限制，不是所有中文或英文文本的規律。
- 未提供 Armstrong 英文原著，無法驗證特定英中句法轉換；單一譯本也不能代表所有台灣文體。
- Markdown 轉換有缺字、拆行和偽表格。未恢復的中文例句不會被當作精確雙語證據。
- 書中法律、醫學及機構案例屬歷史語料；本技能不替原文更新事實或補充專業建議。

## License

[MIT License](LICENSE) — Copyright (c) 2026 Ariel Lee。

MIT 僅涵蓋本倉庫原創指令與綜合撰寫內容，不涵蓋來源書籍、出版圖像或其他第三方材料；相關權利仍屬原權利人。倉庫不散布原書全文或原始抽取文字。朱怡康譯筆觀察不表示譯者認可、參與或背書。另見 [NOTICE.md](NOTICE.md)。
