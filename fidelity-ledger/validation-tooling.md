# 現行檢查範圍

2026-12-01。專案 CI 依來源清單驗證參照的數量、路由及五個區段，並核對核心內的四個階段。發布版面另用上游 `validate_library.py --layout published-repo` 檢查，只包含技能、發現入口、維護及專案檔案。直接對平日翻譯的本機工作目錄執行該上游檢查時，使用者既有的 `output/` 與 `translations/` 也被計為額外目錄。兩個目錄未納入套件。個別來源的語義審查與譯文試用有各自的證據。[逐份審查](coverage-audit.md) · [試譯](final-copy-trials.md)

篇幅檢查依七份輸入清單所記的各檔下限執行，會列出計數與下限並對不足的檔案傳回失敗。以擴寫前的七份參照測試，七份都被正確標為不足。計數另以 Books-to-Skill-Refs 的標準計數器交叉核對。[篇幅明細](reference-lengths.md)

這次發布版面的檢查有三則篇幅提醒。核心檔、余光中及 Williams／Bizup 參照超出工具的規劃比較帶。覆核後保留核心的四階段驗收條件、余文區分適用語體的例外，以及《Style》六課各自的修訂手法。其餘檢查通過。[驗證結果](validation.json)

---

## 早期發布版面的工具修正紀錄

The upstream local published-repository validator initially rejected the destination's existing `.github/` directory and warned on `CHANGELOG.md` / `NOTICE.md`. A narrow local compatibility correction allows these project files only in `published-repo` mode. It does not relax the nested runtime layout, reference routing or the prohibition on `chapters/` directories. A regression test checks allowed scaffolding, rejection of chapter directories and unchanged nested mode.

The corrected tool was used on the actual staged repository. Its full unit suite passed: **260 tests**. The authoring skill lint and good-library fixture also passed; the authoring skill lint retains its existing body-size warning. That earlier translator package passed its published-layout validation without warnings. The authoring-tool working tree already contained unrelated modifications; only the narrow compatibility change was added, and no authoring-tool changes are included in the translator repository or pushed to its remote.

Destination CI executes `fidelity-ledger/check_repo.py`, a standard-library packaging check. This is a structural check, not a behavioral language-model evaluation. Runtime hashes are included in `repository-check.json`; the behavioral state at the time of that earlier check was `unrun`. See the [current editorial trials](evaluation.md) for subsequent tests.
