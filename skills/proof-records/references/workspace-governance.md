# Workspace governance

Use this guide when auditing, cleaning, reorganizing, or synchronizing multi-repository workspaces (such as `G:\Recomps e Mods`) so drift, orphan worktrees, duplicate tool binaries, bloated docs, and multi-agent collisions are caught automatically before edits begin.

## Automated gate

Run the workspace's declarative governance audit in read-only mode before reorganizing folders, syncing branches, or preparing test builds:

```powershell
pwsh -NoProfile -File "G:\Recomps e Mods\governance\Invoke-RecompAudit.ps1" -CheckConflicts
```

Policy configuration lives in `G:\Recomps e Mods\governance\policy.json` (and operational guide in `GOVERNANCE.md`). To reuse the same script in another workspace (e.g., `D:\IA\Projects`), pass `-PolicyPath <custom-policy.json>`; optional keys `requiredExcludedPaths` (default `["android"]`), `docHealthFiles` (default `["README.md","ROADMAP.md","HANDOFF.md"]`), and `warnOnExtraBranches` (default `false`) adapt `G5`, `G4`, and `G1` without changing the script. The script exits `0` when zero `FAIL` findings occur and `1` otherwise.

| Rule | Check | Policy behavior |
| --- | --- | --- |
| `G1` | Permanent branches (`main`, `dev`, `tests`) | Idle repos must keep the 3 permanent branches; branches attached to preserved worktrees report `WARN`; agent-locked repos report `WARN`. |
| `G2` | Worktree and retention caps | Enforces `maxWorktrees` per repo and `maxItems` in watched backup/build/validation folders. |
| `G3` | Orphan `.git` and heavy duplicate tools | Flags 0-commit `.git` roots and duplicated heavy tool directories (`>= minDuplicateToolMB`) outside the shared tool hub (`_Arsenal`). |
| `G4` | Required docs and bloat guard | Verifies `README.md`, `ROADMAP.md`, `HANDOFF.md`, and notices; flags root docs above `maxDocLines` / `maxDocBytes` so history is archived under `docs/historico/`. |
| `G5` | NTFS junctions and exclusions | Verifies protected junction targets remain intact and ensures excluded paths (such as `android`) are never inspected or modified. |
| `G6` | Read-only conflict probe | Runs `git merge-tree --write-tree main dev` when `-CheckConflicts` is set without modifying working trees. |
| `G7` | Multi-agent locks and proof records | Lists `.agent-lock.json` or `activeAgent: true` locks and checks `logs/verification/` for `verification.md` records. |
| `G8` | Quarantine hygiene (`_apagar`) | Reports `WARN` when pending items remain in `_apagar` awaiting manual review/deletion. |

## Multi-agent coordination

- Before editing code, `.git`, or branches in a shared repo, check `.agent-lock.json` (template at `governance/templates/agent-lock.template.json`) and `G7` output.
- On locked repositories, stay read-only and record findings/conflict recipes in an untracked `audit-gemini.md` instead of mutating tracked files.
- Never inspect or touch paths listed in `excludedPaths` (e.g., `android`).

## Safe cleanup and self-tests

- Move approved cleanup candidates to `_apagar/` preserving relative paths, with plan CSV, SHA-256 log CSV, and a syntax-checked `desfazer.ps1` undo script in `logs/cleanup/`.
- Run the governance self-test suite after changing `policy.json` or `Invoke-RecompAudit.ps1`:

```powershell
pwsh -NoProfile -File "G:\Recomps e Mods\governance\Test-RecompAudit.ps1"
```

---

## Resumo em Português (PT-BR)
Rode `Invoke-RecompAudit.ps1 -CheckConflicts` em modo somente leitura antes de reorganizar pastas ou sincronizar branches (`G1`–`G8`). Respeite `.agent-lock.json`, `excludedPaths` (`android`) e as junções NTFS. Limpezas vão sempre para `_apagar` com CSV, hash SHA-256 e `desfazer.ps1`. Ao alterar a política, valide com `Test-RecompAudit.ps1`.
