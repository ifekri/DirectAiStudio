<div align="center">
  <img src="plugins/DirectAiStudio/assets/logo.svg" alt="DirectAiStudio Logo" width="112" height="112" />
  <h1>DirectAiStudio</h1>
  <p>
    <strong>27 Agent Skills for Screenwriting, Television Writing &amp; Dramaturgy</strong><br />
    Distilled from 47 craft books and 23 volumes of published scripts, scores, and plays.
  </p>

  <p>
    <a href="https://github.com/ifekri/DirectAiStudio/actions/workflows/validate.yml">
      <img src="https://github.com/ifekri/DirectAiStudio/actions/workflows/validate.yml/badge.svg" alt="Validate Skills &amp; Manifests" />
    </a>
    <img src="https://img.shields.io/badge/skills-27-F59E0B?style=flat" alt="27 Skills" />
    <img src="https://img.shields.io/badge/reference%20docs-79-0EA5E9?style=flat" alt="79 Reference Docs" />
    <img src="https://img.shields.io/badge/platforms-Claude%20Code%20%7C%20Antigravity%20%7C%20Cursor%20%7C%20Codex-6366F1?style=flat" alt="Multi-Platform Agent Skills" />
    <a href="LICENSE">
      <img src="https://img.shields.io/badge/license-MIT-10B981?style=flat" alt="MIT License" />
    </a>
  </p>
</div>

---

## Overview

**DirectAiStudio** turns AI coding and writing agents into a structured, production-grade writers' room. Instead of generic writing tips, it ships **27 modular skills** (79 Markdown reference files, 23,000+ lines) built around concrete **stage worksheets**, **quantified diagnostic checklists**, **primary-text case studies**, and **cross-session `story-bible.md` state persistence**.

### Highlights

- **Orchestrated Pipelines (`sw-workflow`)**: Dedicated stage tables for **Feature Films / Stage Plays** (Stages 0–7), **TV & Streaming Series** (Stages S0–S7), and **Classical Chinese Opera** (_Banqiang_ X0–X6 and _Qupai_ Q0–Q6).
- **Persistent Story Bible**: Records locked decisions, stage deliverables, and revision logs in `story-bible.md` so multi-session script development never loses narrative continuity.
- **Diagnostic Checklists**: Structured audits across Structure, Character, Dialogue, Scene Craft, Format, Genre Anatomy, and Organic Story Anatomy to catch weak Act IIs, flat antagonists, or missing value shifts.
- **Global Craft Coverage**: Synthesizes Hollywood classic/modern methods alongside Japanese, Korean, French, Mainland Chinese, and classical Chinese opera dramaturgy—plus deep auteur breakdowns of **Anton Chekhov**, **Yasujiro Ozu**, and **Jesse Armstrong (_Succession_)**.
- **Multilingual Output with Terminology Anchoring**: Respond in any language while anchoring technical craft terms back to their original source vocabulary via [`terms.md`](plugins/DirectAiStudio/skills/sw-workflow/terms.md).

---

## Quick Start & Installation

### Claude Code (Plugin Marketplace)

```bash
/plugin marketplace add ifekri/DirectAiStudio
/plugin install direct-ai-studio@direct-ai-studio
```

### Agent Skills CLI (Claude Code, Cursor, Codex, Windsurf, OpenCode)

```bash
npx skills add ifekri/DirectAiStudio
```

### Google Antigravity

Clone the repository and copy (or symlink) the plugin folder into your Antigravity plugins directory:

```bash
git clone https://github.com/ifekri/DirectAiStudio.git
```

- **macOS / Linux**: copy `plugins/DirectAiStudio` to `~/.gemini/config/plugins/direct-ai-studio`
- **Windows (PowerShell)**:

```powershell
Copy-Item -Recurse -Path ".\DirectAiStudio\plugins\DirectAiStudio" -Destination "$env:USERPROFILE\.gemini\config\plugins\direct-ai-studio"
```

### Manual Installation

Copy any subset (or all) of `plugins/DirectAiStudio/skills/*` into your agent's skills directory (for example, `.claude/skills/`, `.cursor/skills/`, or `.agents/skills/`).

---

## Workflow Architecture

[`sw-workflow`](plugins/DirectAiStudio/skills/sw-workflow/SKILL.md) acts as the project orchestrator, routing each project into the right production pipeline and syncing conclusions into `story-bible.md`:

```mermaid
flowchart LR
    U["User Brief / Script Draft"] --> W["sw-workflow (Orchestrator)"]
    W --> F["Feature & Stage Track (Stages 0-7)"]
    W --> S["TV & Streaming Series Track (Stages S0-S7)"]
    W --> O["Chinese Opera Track (Banqiang X0-X6 / Qupai Q0-Q6)"]

    F --> FC["Premise -> Structure -> Character -> Scenes -> Draft -> Revision -> Submission"]
    S --> SC["Engine -> Character Web & Arc -> Bible -> Pilot -> Writers' Room -> Draft -> Pitch"]
    O --> OC["Mode & System -> Main Line -> Role Types -> Aria / Qupai -> Draft -> Music Review"]

    FC --> B[("story-bible.md + terms.md")]
    SC --> B
    OC --> B
```

---

## Skill Catalog (27 Skills)

### 1. Project Orchestration (1)

| Skill                                                               | Focus                                                                                                                                                                                                              |
| :------------------------------------------------------------------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`sw-workflow`](plugins/DirectAiStudio/skills/sw-workflow/SKILL.md) | Master project orchestrator: feature, series, and opera stage maps, `story-bible.md` state persistence, advisory exit checks, and cross-language [`terms.md`](plugins/DirectAiStudio/skills/sw-workflow/terms.md). |

### 2. Feature Film & Dramatic Craft (10)

| Skill                                                                                   | Focus                                                                                                                                                   |
| :-------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [`sw-premise-theme`](plugins/DirectAiStudio/skills/sw-premise-theme/SKILL.md)           | Subject selection, Egri's premise, McKee's controlling idea, Cron's misbelief, dramatic core (_xihe_), and logline vetting.                             |
| [`sw-story-structure`](plugins/DirectAiStudio/skills/sw-story-structure/SKILL.md)       | Field's paradigm, Snyder's 15-beat sheet & 40-card board, McKee's hierarchy, Hoxter's 9 beats, Hicks's 3-act psychology, and Lu Jun's _qichengzhuanhe_. |
| [`sw-truby-anatomy`](plugins/DirectAiStudio/skills/sw-truby-anatomy/SKILL.md)           | John Truby's organic story anatomy: designing principle, 7 key steps, 22-step structure, four-corner opposition, and story world.                       |
| [`sw-genre-anatomy`](plugins/DirectAiStudio/skills/sw-genre-anatomy/SKILL.md)           | John Truby's _The Anatomy of Genres_: genre life-philosophies, beat systems, 3–4 genre hybrids, and transcending genre conventions.                     |
| [`sw-character-conflict`](plugins/DirectAiStudio/skills/sw-character-conflict/SKILL.md) | 3D characters, unity of opposites, orchestration, pivotal character, antagonist engineering, and rising vs. static/jumping conflict.                    |
| [`sw-character-bio`](plugins/DirectAiStudio/skills/sw-character-bio/SKILL.md)           | Character bios, breakdowns, and cast lists by medium and recipient (US/UK spec, series bible, Japanese/Korean/Chinese/opera submissions).               |
| [`sw-scene-craft`](plugins/DirectAiStudio/skills/sw-scene-craft/SKILL.md)               | Scene value shifts, action/reaction beats, text vs. subtext, sequence design, pacing, transitions, and visual motif systems.                            |
| [`sw-dialogue`](plugins/DirectAiStudio/skills/sw-dialogue/SKILL.md)                     | Dialogue as action, said/unsaid/unsayable, exposition as ammunition, character voice distinctiveness, and revision diagnostics.                         |
| [`sw-format-adaptation`](plugins/DirectAiStudio/skills/sw-format-adaptation/SKILL.md)   | Screenplay page craft (Fountain/Hollywood, Chinese scene-number, Japanese formats), draft chains, revision discipline, and adaptation rules.            |
| [`sw-industry-business`](plugins/DirectAiStudio/skills/sw-industry-business/SKILL.md)   | Commercial idea vetting (PROBLEM test), query letters, pitching, agents, options, WGA credits, gross vs. net, and career strategy.                      |

### 3. Television & Streaming Series (6)

| Skill                                                                                           | Focus                                                                                                                                                  |
| :---------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`sw-series-engine-bible`](plugins/DirectAiStudio/skills/sw-series-engine-bible/SKILL.md)       | Repeatable series engine/franchise, conflict character webs, pilot types, springboards, pitch decks, and series bibles.                                |
| [`sw-series-structure`](plugins/DirectAiStudio/skills/sw-series-structure/SKILL.md)             | Cold opens/teasers, broadcast 4/5/6-act grids, streaming invisible-act tests, act outs, A/B/C story weaving, and season arcs.                          |
| [`sw-writers-room`](plugins/DirectAiStudio/skills/sw-writers-room/SKILL.md)                     | Cracking stories collectively, beat sheets, outlines, 14-day/6-week schedules, notes discipline, staffing ladders, and production rewrites.            |
| [`sw-sitcom-comedy`](plugins/DirectAiStudio/skills/sw-sitcom-comedy/SKILL.md)                   | Half-hour comedy & sitcom craft: premise-driven comedy, setup/punchline mechanics, toppers, running gags, and multi-cam vs. single-cam rooms.          |
| [`sw-series-case-studies`](plugins/DirectAiStudio/skills/sw-series-case-studies/SKILL.md)       | Primary-text breakdowns of _The West Wing_, _The Sopranos_, _Downton Abbey_, _Fleabag_, Calvisi's pilot beat sheets, Yuji Sakamoto, and Noh Hee-kyung. |
| [`succession-series-writing`](plugins/DirectAiStudio/skills/succession-series-writing/SKILL.md) | Complete 4-season (39-episode) craft study of Jesse Armstrong's _Succession_ shooting scripts: invisible acts, container episodes, and finale design.  |

### 4. International Screenwriting Traditions (3)

| Skill                                                                                                     | Focus                                                                                                                                               |
| :-------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`sw-chinese-series-practice`](plugins/DirectAiStudio/skills/sw-chinese-series-practice/SKILL.md)         | Mainland Chinese TV drama craft, 3-min/15-min/episode-end suspense rules, planning/producer/contract document chains, and filing/review milestones. |
| [`sw-japanese-screenwriting`](plugins/DirectAiStudio/skills/sw-japanese-screenwriting/SKILL.md)           | Non-Hollywood Japanese screenwriting from 10 directors & writers (_kishotenketsu_, fragment-first, delayed theme, _kikakusho_, _tsukkomi_ comedy).  |
| [`sw-korean-french-screenwriting`](plugins/DirectAiStudio/skills/sw-korean-french-screenwriting/SKILL.md) | Korean commercial drama (Oh Seung-uk, Choi Seok-hwan: field research, genre promise, trio model) & French auteur practice (Frédéric Auburtin).      |

### 5. Master Auteurs & Feature Case Studies (3)

| Skill                                                                                         | Focus                                                                                                                                                         |
| :-------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [`chekhov-dramaturgy`](plugins/DirectAiStudio/skills/chekhov-dramaturgy/SKILL.md)             | Anton Chekhov's complete plays: four-act mood structure, offstage events, no-villain environmental conflict, half-step-off dialogue, and three-layer endings. |
| [`ozu-screenplay-style`](plugins/DirectAiStudio/skills/ozu-screenplay-style/SKILL.md)         | Yasujiro Ozu & Kogo Noda's six screenplays: off-screen major events, pillow-shot breaks, minimal-syllable confessions, and diminishing endings.               |
| [`sw-american-case-studies`](plugins/DirectAiStudio/skills/sw-american-case-studies/SKILL.md) | Worked Hollywood film analyses: Westerns, screwball comedy, Billy Wilder, Hitchcock, _Mildred Pierce_, _Fargo_, _Eternal Sunshine_, _Chinatown_, and more.    |

### 6. Classical Chinese Opera (_Xiqu_) Dramaturgy (4)

| Skill                                                                                                       | Focus                                                                                                                                                                  |
| :---------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`sw-chinese-opera-banqiang`](plugins/DirectAiStudio/skills/sw-chinese-opera-banqiang/SKILL.md)             | _Banqiang_ (beat-tune) playwriting (Peking, Yu, Yue, Qinqiang, Ping, Hu, Sichuan _tanxi_): performance modes, _banshi_, _hangdang_ role types, and _shisanzhe_ rhymes. |
| [`sw-chinese-opera-banqiang-cases`](plugins/DirectAiStudio/skills/sw-chinese-opera-banqiang-cases/SKILL.md) | Full-script _banqiang_ case studies & creation records (_Suolin Nang_, _Shajiabang_, _Chaoyanggou_, _White Snake_, Yue opera, and regional operas).                    |
| [`sw-chinese-opera-qupai`](plugins/DirectAiStudio/skills/sw-chinese-opera-qupai/SKILL.md)                   | _Qupai_ (labeled-tune) playwriting (Yuan _zaju_, Ming-Qing _chuanqi_, Kunqu, Sichuan _gaoqiang_): musical modes, suites, _tianci_ lyric-setting, and prosody.          |
| [`sw-chinese-opera-qupai-cases`](plugins/DirectAiStudio/skills/sw-chinese-opera-qupai-cases/SKILL.md)       | Act-by-act _qupai_ script corpus: Guan Hanqing's _zaju_, _The Peony Pavilion_, _The Peach Blossom Fan_, _The Palace of Eternal Life_, and _Bashan Xiucai_.             |

---

## Example Prompts

Once installed, prompt your agent naturally—skills activate automatically based on your task:

- **Start a Feature Screenplay**:
  > "Using `sw-workflow`, help me develop a grounded sci-fi thriller screenplay from scratch. Start Stage 0 and Stage 1, and initialize `story-bible.md`."
- **Build a TV Series Bible & Pilot**:
  > "Design a 1-hour prestige drama series set in a port authority customs office. Prove the series engine first (`sw-series-engine-bible`), build the conflict web, and outline the pilot acts (`sw-series-structure`)."
- **Diagnose an Existing Draft**:
  > "Reverse-fill `story-bible.md` from `draft-v1.fountain` and run the diagnostic checklists across structure, character, scene craft, dialogue, and format."
- **Write in an Auteur Mode**:
  > "Rewrite this family dinner scene using `ozu-screenplay-style`—keep the real crisis off-screen and express the tension through domestic routine and minimal-syllable subtext."

---

## Multilingual Support

All skill source files are written in English for universal readability, while every skill follows three cross-language rules defined in [`sw-workflow/SKILL.md`](plugins/DirectAiStudio/skills/sw-workflow/SKILL.md) and [`sw-workflow/terms.md`](plugins/DirectAiStudio/skills/sw-workflow/terms.md):

1. **Output language matches your prompt**: Ask in English, Persian, Chinese, Japanese, Korean, French, or any other language and the agent responds in that language.
2. **Terminology anchoring**: Established craft terms (such as _logline_, _act out_, _beat sheet_, _showrunner_, _controlling idea_) are anchored to their original terms rather than coined ad hoc.
3. **Script body independence**: You can discuss notes in one language while keeping the screenplay body itself in another language and its native format.

---

## Repository Structure

```text
DirectAiStudio/
├── .claude-plugin/
│   └── marketplace.json               # Claude Code plugin marketplace manifest
├── .github/
│   ├── ISSUE_TEMPLATE/                # Bug report & skill request templates
│   ├── PULL_REQUEST_TEMPLATE.md       # PR review checklist
│   └── workflows/
│       └── validate.yml               # CI validation for manifests, YAML & links
├── plugins/
│   └── DirectAiStudio/
│       ├── .claude-plugin/
│       │   └── plugin.json            # Claude Code plugin manifest
│       ├── assets/
│       │   └── logo.svg               # Plugin vector logo
│       ├── skills/                    # 27 skill folders (79 Markdown files)
│       │   ├── chekhov-dramaturgy/
│       │   ├── ozu-screenplay-style/
│       │   ├── succession-series-writing/
│       │   ├── sw-workflow/
│       │   └── ... (23 more sw-* skills)
│       ├── plugin.json                # Antigravity plugin manifest
│       └── README.md                  # Plugin bundle overview
├── scripts/
│   └── validate_skills.py             # Zero-dependency repository validator
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

---

## Validation

DirectAiStudio includes a zero-dependency Python 3 validator that checks all plugin manifests, YAML frontmatter syntax, kebab-case naming, relative links, cross-skill references, UTF-8 encoding, and LF line endings:

```bash
python scripts/validate_skills.py
```

The same check runs automatically in GitHub Actions on every push and pull request.

---

## Contributing

Contributions—including craft refinements, worked case studies, diagnostic checklists, and new skills—are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md) before opening a pull request.

---

## Attribution & License

Released under the [MIT License](LICENSE).

- Original screenwriting & dramaturgy skill corpus copyright &copy; 2026 **Terry Jia**.
- DirectAiStudio packaging, plugin manifests, validation tooling, and repository curation copyright &copy; 2026 **M. Reza Fekri** ([@ifekri](https://github.com/ifekri)).
