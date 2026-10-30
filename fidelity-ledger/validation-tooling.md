# Validation tooling

The upstream local published-repository validator initially rejected the destination's existing `.github/` directory and warned on `CHANGELOG.md` / `NOTICE.md`. A narrow local compatibility correction allows these project files only in `published-repo` mode. It does not relax the nested runtime layout, reference routing or the prohibition on `chapters/` directories. A regression test checks allowed scaffolding, rejection of chapter directories and unchanged nested mode.

The corrected tool was used on the actual staged repository. Its full unit suite passed: **260 tests**. The authoring skill lint and good-library fixture also passed; the authoring skill lint retains its existing body-size warning. The translator's own published-layout validation has no errors or warnings. The authoring-tool working tree already contained unrelated modifications; only the narrow compatibility change was added, and no authoring-tool changes are included in the translator repository or pushed to its remote.

Destination CI executes `fidelity-ledger/check_repo.py`, a standard-library packaging check. This is a structural check, not a behavioral language-model evaluation. Runtime hashes are included in `repository-check.json`; the recorded behavioral state is `unrun`.
