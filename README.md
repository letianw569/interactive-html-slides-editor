# interactive-html-slides-editor

> **A zero-dependency, non-invasive Live Edit Mode patch & AI Agent Skill for HTML presentations** — built especially for decks with interactive `<canvas>` simulations, 3D animations, and SVG scientific diagrams.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Dependencies: Zero](https://img.shields.io/badge/npm%20dependencies-0-emerald.svg)](#why-this-exists)
[![Offline Ready](https://img.shields.io/badge/offline-100%25%20ready-success.svg)](#features)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-violet.svg)](#use-as-an-ai-agent-skill)

**[English](#features) · [中文说明](#中文说明)**

---

## Why This Exists

AI coding agents (Claude Code, Codex, Antigravity, Cursor) are great at generating gorgeous single-file HTML presentations with live physics simulations, charts, and animations — **until you just want to change two words, delete a bullet, or swap a screenshot.** Re-prompting AI for tiny copy edits is slow and often breaks the rest of your layout.

Existing projects already cover editable *static DOM* HTML slides:
- [`zarazhangrui/frontend-slides`](https://github.com/zarazhangrui/frontend-slides) — popular zero-dependency HTML slide generation skill.
- [`archlizheng/frontend-slides-editable`](https://github.com/archlizheng/frontend-slides-editable) — adds drag-and-resize editing for DOM slide templates (keeps SVG details locked and avoids `<canvas>` script decks).
- [`siryeah/editable-html-slides`](https://github.com/siryeah/editable-html-slides) — lightweight single-file HTML editing controls.

**What makes this repo different?** It is designed as a **non-invasive, drop-in post-processor** for *any* existing HTML presentation — including decks full of live `<canvas>` / WebGL / 3D simulations and SVG vector diagrams:

| Capability | Static DOM Editors | `interactive-html-slides-editor` |
| :--- | :---: | :---: |
| Works on existing hand-coded / AI HTML decks | Usually template-locked | **Yes** — 1 idempotent command |
| Protects live `<canvas>` / `.sim-box` animations | Often avoided or broken | **Yes** — non-destructive hybrid Undo/Redo |
| Edit SVG `<text>` diagram labels inline | Often locked | **Yes** — click any `<text>` to edit + resize |
| Add / Duplicate / Reorder / Delete modules | Partial | **Yes** — hover pill (`↑ ↓ ⧉ 🗑`) + `+ Add ▾` |
| Insert / Replace / Resize / Delete offline images | Varies | **Yes** — picker, drag-drop, `Ctrl+V` → auto base64 |
| Prevents draft collisions on re-opened exports | Varies | **Yes** — `<meta name="es-rev">` revision check |
| Direct file overwrite (`Ctrl+S`) | Some | **Yes** — File System Access API + download fallback |

---

## Features

- **Zero runtime dependencies**: Pure HTML/CSS/JS injected between `<!-- ES-EDITOR:START -->` and `<!-- ES-EDITOR:END -->`.
- **Clean Presentation Mode**: Shows only a compact, semi-transparent `✎ Edit` pill in the bottom-right corner (`E` shortcut).
- **Centered Edit Bar**: Expands to a top-center bar (`Edit Mode | + Add ▾ | Undo | Redo | Save | Export | Done`) so it never collides with bottom slide navigation docks.
- **Direct text editing & formatting**: Click any heading, paragraph, bullet, table cell, formula box, or badge; select text for a floating toolbar (**B / I / U**, **A− / A+**, 6 accent swatches, Clear).
- **Keyboard shortcut guard**: Capture-phase listener blocks `Space`, `←`, `→`, `PageUp/Down`, `O`, `D`, `F`, `T` while typing so you never accidentally flip slides.
- **Module management**: Hover any `.card`, `.callout`, `.eq-box`, `.visual-frame`, `li`, or added block to move (`↑`/`↓`), duplicate (`⧉`), or delete (`🗑`). Blocks containing `<canvas>` or `.sim-box` are automatically protected.
- **`+ Add ▾` menu**: Insert **Image**, **Text Block**, **Card**, **Callout**, **Bullet Point**, or **Formula Box**.
- **Offline image embedding**: Insert via file picker, **drag-and-drop**, or **`Ctrl+V` clipboard paste**. Large images (>1600 px) are auto-resized and embedded as base64 data URIs. Hover any `<img>` to replace, resize (`−`/`+`), or delete.
- **Inline SVG `<text>` editor**: Click any SVG text label in Edit Mode to edit text and font size.
- **Hybrid Undo/Redo stack**: Text/SVG/checkbox edits restore values in place; structural add/move/delete/image edits re-insert the exact DOM nodes — keeping all JS listeners alive.
- **Clean HTML serialization**: `Save` (`Ctrl+S`) overwrites in place in Chrome/Edge via the File System Access API; `Export` downloads a clean HTML file stripped of temporary editing attributes while keeping Edit Mode embedded for future edits.

---

## Quick Start

### 1. Inject Edit Mode into any HTML presentation

```bash
python scripts/inject_editor.py path/to/your-slides.html
```

You can pass multiple files at once:

```bash
python scripts/inject_editor.py index.html standalone.html
```

Re-running the command is **idempotent** — it cleanly replaces the block between `<!-- ES-EDITOR:START -->` and `<!-- ES-EDITOR:END -->` without duplicating CSS/JS.

### 2. Try it on the included demo

Open [`examples/demo.html`](./examples/demo.html) directly in any modern browser, press **`E`** (or click **`✎ Edit`**), edit the text / SVG label / live-safe modules, and test **`Ctrl+S`** / **`Export`**.

### Keyboard Shortcuts

| Key | Mode | Action |
| :--- | :--- | :--- |
| `E` | Presenting | Enter Edit Mode |
| `Esc` | Editing | Exit Edit Mode (or close open popover/menu) |
| `Ctrl+S` / `Cmd+S` | Editing | Save HTML directly (or download fallback) |
| `Ctrl+V` / `Cmd+V` | Editing | Paste image from clipboard as embedded base64 |
| `Ctrl+B` / `I` / `U` | Editing | Bold / Italic / Underline selected text |

---

## Use as an AI Agent Skill

Works with **Google Antigravity**, **Claude Code**, **Codex**, and any agent supporting `SKILL.md`:

- **Antigravity (global)**: copy `SKILL.md`, `assets/`, and `scripts/` to `~/.gemini/config/skills/editable-html-slides/`.
- **Workspace-scoped**: copy them to `.agents/skills/editable-html-slides/` inside your project.

Once installed, ask your agent: *"Add Live Edit Mode to this HTML presentation"* or *"Build a single-file interactive HTML deck and make it editable."*

---

## Repository Structure

```text
interactive-html-slides-editor/
├── SKILL.md                      # AI Agent Skill specification
├── assets/
│   └── editor-snippet.html       # Zero-dependency CSS + JS Live Edit Mode patch
├── scripts/
│   └── inject_editor.py          # Idempotent HTML injector + revision stamper
├── examples/
│   └── demo.html                 # Minimal interactive Canvas + SVG demo deck
├── LICENSE                       # MIT
└── README.md
```

---

## Known Limitations & Roadmap

- **Text drawn inside `<canvas>`**: Canvas pixels are not DOM nodes. Best practice is keeping static diagram labels in SVG `<text>` or centralizing canvas text strings in a `const LABELS = { ... }` object.
- **Direct file overwrite (`Save`)**: Supported via File System Access API in Chromium-based browsers (Chrome/Edge); Firefox/Safari fall back gracefully to downloading the edited `.html` file.
- **Planned improvements**: Slide-level add/duplicate/delete/reorder, optional `LABELS` JSON editor panel for `<canvas>` text, and configurable theme color palettes in the formatting toolbar.

---

## 中文说明

一个**零依赖、无侵入、100% 离线**的 HTML 演示文稿可视化编辑补丁与 AI Agent Skill，特别适合包含 **实时 `<canvas>` 物理仿真、3D 动画与 SVG 矢量图**的演示文稿。

- **解决痛点**：AI 生成的交互式 HTML PPT 效果很好，但每次改两个字、删一句话、换张图都要重新跟 AI 对话非常麻烦。
- **差异化优势**：相比市面上已有的纯静态 DOM 模板编辑器（如 `frontend-slides-editable`），本项目通过 **“混合 DOM 操作撤销栈”** 保护 `<canvas>` 与交互控件的事件监听不被断开，并额外支持 **点击编辑 SVG `<text>` 标签**、**任意已有 HTML 一条命令无损注入**、**拖拽/粘贴图片自动压缩转 base64 离线内嵌**、以及 **`<meta name="es-rev">` 草稿版本防冲突**。
- **一键使用**：运行 `python scripts/inject_editor.py 你的课件.html`，浏览器打开后按 **`E`** 或点右下角 **`✎ Edit`** 即可像 PPT 一样原地编辑并 **`Ctrl+S` 保存 / `Export` 导出**。

---

## Credits & License

Inspired by the broader HTML-slides-for-agents ecosystem ([`frontend-slides`](https://github.com/zarazhangrui/frontend-slides), [`frontend-slides-editable`](https://github.com/archlizheng/frontend-slides-editable), [`editable-html-slides`](https://github.com/siryeah/editable-html-slides)).

Released under the [MIT License](./LICENSE).
