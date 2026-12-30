# Proof Forge

Proof Forge is a unified agent skill for disciplined software work: clarify intent, plan changes, debug systematically, and verify outcomes with reproducible evidence. It combines workflow techniques derived from [obra/superpowers](https://github.com/obra/superpowers) with the evidence practices of `spec-to-proof`.

## Install

Clone this repository into your user skill directory. For Codex on Windows:

```powershell
git clone https://github.com/Neguchads/proof-forge.git "$env:USERPROFILE\.agents\skills\proof-forge"
```

Restart the agent session so it discovers the skill. To update an existing clone, run `git pull` from that directory.

The repository root is the `proof-forge` skill. It contains the main `SKILL.md`, 18 internal skills, references, and validation scripts.

## Validate

Python 3 is required. From the repository root:

```powershell
python .\scripts\pf-lint.py
python .\scripts\pf-benchmark.py
```

The lint checks package structure and links. The benchmark checks for required wording; a full score confirms structural coverage, not behavioral compliance.

## License and attribution

MIT. This package includes and adapts material from [Superpowers](https://github.com/obra/superpowers), licensed under MIT. The original copyright and permission notice are preserved in `LICENSE`.