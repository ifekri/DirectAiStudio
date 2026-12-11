# Changelog

All notable changes to **DirectAiStudio** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-11

### Added

- **27 Agent Skills** (79 Markdown files, 23,000+ lines) under `plugins/DirectAiStudio/skills/` covering feature film craft, television & streaming series, writers' room operations, international screenwriting traditions, master auteurs (Chekhov, Ozu, Jesse Armstrong), and classical Chinese opera (*banqiang* and *qupai*).
- **Multi-Platform Plugin Packaging**:
  - Claude Code marketplace manifest (`.claude-plugin/marketplace.json`) and plugin manifest (`plugins/DirectAiStudio/.claude-plugin/plugin.json`).
  - Antigravity plugin manifest (`plugins/DirectAiStudio/plugin.json`) and vector logo (`plugins/DirectAiStudio/assets/logo.svg`).
- **Automated Validation & CI**:
  - Zero-dependency validator (`scripts/validate_skills.py`) checking manifests, YAML frontmatter, relative links, cross-skill references, UTF-8 encoding, and LF line endings.
  - GitHub Actions workflow (`.github/workflows/validate.yml`) running on pushes and pull requests.
- **Open-Source Community Documentation**:
  - Comprehensive `README.md` with architecture diagram, full 27-skill catalog, and multi-platform installation instructions.
  - `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.editorconfig`, and GitHub issue/PR templates.

### Fixed

- Restored 55 corrupted text and cross-skill reference entries (including `sw-japanese-screenwriting` and `sw-korean-french-screenwriting` frontmatter names and links).
- Quoted YAML frontmatter `description` fields containing `: ` in `sw-chinese-opera-banqiang-cases`, `sw-dialogue`, and `sw-japanese-screenwriting` for strict YAML 1.2 compliance.
