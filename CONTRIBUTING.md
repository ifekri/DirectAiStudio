# Contributing to DirectAiStudio

Thank you for considering contributing to **DirectAiStudio**! This project maintains a curated suite of screenwriting, television writing, and dramaturgy agent skills designed to work reliably across Claude Code, Antigravity, Cursor, Codex, and other Agent Skills-compatible tools.

## Ways to Contribute

- **Fix errors or broken references** in existing skills, checklists, or terminology tables.
- **Expand worked examples** in `reference*.md` files with verifiable primary-text citations.
- **Propose a new craft skill** (e.g., documentary structure, interactive narrative, radio/audio drama, European or Iranian cinema dramaturgy).
- **Improve tooling & documentation** (validation checks, installation guides, or workflow templates).

## Skill Authoring Standards

Every skill lives in its own directory under `plugins/DirectAiStudio/skills/<skill-name>/`:

1. **Directory & Frontmatter Name**:
   - Use lowercase `kebab-case` (e.g., `sw-audio-drama`).
   - `SKILL.md` must begin with valid YAML frontmatter containing `name` (exact match to directory name) and `description`.
   - If `description` contains `: ` or ` #`, wrap the entire value in double quotes (`"..."`) so strict YAML 1.2 parsers never fail.
2. **Progressive Disclosure**:
   - Keep `SKILL.md` focused on actionable methods, routing rules, worksheets, and diagnostic checklists.
   - Move long examples, act-by-act tables, and specimens into sibling `reference.md` (or `reference-*.md`) files linked via relative paths.
3. **Cross-Skill Integration**:
   - Reference other skills using exact backticked skill names (e.g., `` `sw-scene-craft` ``).
   - If adding a new skill, update `plugins/DirectAiStudio/skills/sw-workflow/SKILL.md` and the catalog table in the root `README.md`.
4. **Formatting & Encoding**:
   - UTF-8 without BOM.
   - LF (`\n`) line endings only.
   - Include a top-level `# Title` heading in every `SKILL.md`.

## Local Validation

Before opening a pull request, run the repository validator (Python 3.9+, no dependencies required):

```bash
python scripts/validate_skills.py
```

Ensure it exits with `VALIDATION PASSED` and `0 errors`.

## Submitting a Pull Request

1. Fork the repository and create a descriptive branch from `main` (e.g., `fix/dialogue-checklist` or `feat/add-audio-drama-skill`).
2. Make focused, atomic commits with clear commit messages.
3. Run `python scripts/validate_skills.py` locally.
4. Open a Pull Request using the PR template and describe what changed and why.

## Code of Conduct

All participants are expected to uphold our [Code of Conduct](CODE_OF_CONDUCT.md).
