# 現行檢查範圍

2026-12-06 英文終審調整。CI 逐一核對 Williams 與 Bizup 在第三階段、Orwell 在第四階段，兩者各有一條中譯英預設路由，且在相應的流程正文中有可開啟的參照。CI 也核對英文第三階段的目標地區拼寫、專名與術語檢查，以及第四階段沿用所選英語地區的要求。兩份參照各試五種錯置：錯誤的階段、方向或載入條件、重複表列，以及把正文連結移到另一階段。暫存版本通過，十項錯置均被檢出。另分別移除英文第三、四階段的地區核查文字，兩項都被檢出。先前關於地區用語、篇幅與英文文件的十項測試也重新通過。實際使用情形另見[兩題英譯校訂](evaluation.md)。

2026-12-06。第三階段的兩份英譯中參照分別對應預設台灣用語與明確指定的內地用語，第四階段的全篇句法檢查仍由余光中參照負責。CI 查核工作流程中的階段及載入表所列方向、觸發條件與唯一指派，也查核兩個第三階段地區條目各自在編輯任務欄明列該地區的名稱與術語。何譯正文下限為 6,300 估算 tokens，全檔上限為 6,930。主要文字的計數只辨別中文與英文。地區名稱、慣用術語、繁簡字及引語的實際處理另有[地區用語驗收題](locale-routing-cases.md)。

The December 6 check required English throughout `README.md` and `SKILL.md`. The two transliteration examples share a single paragraph in `SKILL.md`. Only the first line beginning with `**Zionism.**` may contain the listed Chinese examples in single backticks. Each set is allowed only in its own part of the line, separated by the inline label `**Bourgeois and bourgeoisie.**`. CI still reports the file and line of the first unexpected Han character in each file, including any other Chinese text on that line. It scans raw Markdown, including frontmatter, tables, code blocks and diagram labels. References and maintenance records retain their own writing languages.

在發布用暫存目錄執行本機檢查，八份參照通過。上游標準計數器與本機檢查均量得何譯全檔 6,775，去除標題與書目列的正文為 6,405。在獨立暫存副本逐次只改一處，共十項變異，檢查程式均如預期報錯。兩次在技能前置資料或 README 的 Mermaid 標籤各插入一個漢字，四次分別把何譯設為預設、把朱譯指派給明確指定內地的委託、重複何譯路由、將余光中移到第三階段。兩次保留原訂地區的載入條件，但從朱譯或何譯的任務欄各刪去名稱及術語核查。最後兩次把何譯正文加長到超出上限，或只以標題湊足最低字數。每次檢查後均先還原再作下一次變動。

## 2026-12-01 檢查紀錄

2026-12-01。專案 CI 依來源清單驗證參照的數量、路由及五個區段，並核對核心內的四個階段。發布版面另用上游 `validate_library.py --layout published-repo` 檢查，只包含技能、發現入口、維護及專案檔案。直接對平日翻譯的本機工作目錄執行該上游檢查時，使用者既有的 `output/` 與 `translations/` 也被計為額外目錄。兩個目錄未納入套件。個別來源的語義審查與譯文試用有各自的證據。[逐份審查](coverage-audit.md) · [試譯](final-copy-trials.md)

篇幅檢查依七份輸入清單所記的各檔下限執行，會列出計數與下限並對不足的檔案傳回失敗。以擴寫前的七份參照測試，七份都被正確標為不足。計數另以 Books-to-Skill-Refs 的標準計數器交叉核對。[篇幅明細](reference-lengths.md)

本輪另外檢查各檔去除標題、書目與空行後的正文篇幅，核對核心與各參照的主要文字是否符合清單記載的英文或中文。原例可以保留另一種語言。書寫系統的檢查用於攔截整份檔案誤用語言，案例的含義與適用範圍另以指定原書覆核。以暫存副本分別換入舊版中文 Orwell 參照、只加長標題的短正文，以及第三、四階段錯置的路由，三種回歸都由檢查程式報錯。各檔實測見[篇幅明細](reference-lengths.md)。上游驗證另列超出規劃值一成的檔案，詳細比較值與提醒見[發布版面驗證](validation.json)。

---

## 早期發布版面的工具修正紀錄

The upstream local published-repository validator initially rejected the destination's existing `.github/` directory and warned on `CHANGELOG.md` / `NOTICE.md`. A narrow local compatibility correction allows these project files only in `published-repo` mode. It does not relax the nested runtime layout, reference routing or the prohibition on `chapters/` directories. A regression test checks allowed scaffolding, rejection of chapter directories and unchanged nested mode.

The corrected tool was used on the actual staged repository. Its full unit suite passed: **260 tests**. The authoring skill lint and good-library fixture also passed; the authoring skill lint retains its existing body-size warning. That earlier translator package passed its published-layout validation without warnings. The authoring-tool working tree already contained unrelated modifications; only the narrow compatibility change was added, and no authoring-tool changes are included in the translator repository or pushed to its remote.

Destination CI executes `fidelity-ledger/check_repo.py`, a standard-library packaging check. This is a structural check, not a behavioral language-model evaluation. Runtime hashes are included in `repository-check.json`; the behavioral state at the time of that earlier check was `unrun`. See the [current editorial trials](evaluation.md) for subsequent tests.
