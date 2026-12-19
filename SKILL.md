---
name: editable-html-slides
description: >-
  Adds a zero-dependency, PowerPoint-like Live Edit Mode to single-file HTML
  presentations (press E or click Edit to directly edit text, SVG labels,
  add/duplicate/reorder/delete modules, insert/replace/resize/delete offline
  base64 images via picker, drag-drop, or paste, formatting, undo/redo,
  auto-draft in localStorage, and save/export a clean standalone HTML file).
  Use this skill whenever creating a new HTML slide deck or when the user asks
  to make an existing HTML presentation directly editable.
---

# Editable HTML Slides

Gives any offline HTML presentation a built-in, zero-dependency **Live Edit Mode** so users can edit text, add/move/duplicate/delete modules, insert/replace/resize/delete images (automatically embedded as base64 data URIs), and edit SVG diagram labels directly in the browser—without asking AI to regenerate the file—and then save or export a clean `.html` file that stays editable.

## Files in This Skill

- [assets/editor-snippet.html](./assets/editor-snippet.html) — Self-contained CSS + JS editor patch wrapped in `<!-- ES-EDITOR:START --> ... <!-- ES-EDITOR:END -->`.
- [scripts/inject_editor.py](./scripts/inject_editor.py) — Idempotent Python script that inserts or updates the editor block right before `</body>` and adds/updates `<meta name="es-rev">`.

## Built-In Capabilities

- **Text & formatting**: Click any heading, paragraph, bullet, table cell, pill, badge, or formula box; select text for floating **B / I / U**, **A− / A+**, color swatches, and clear formatting.
- **Modules (blocks)**: Hover any `.card`, `.callout`, `.eq-box`, `.chain-item`, `.motor-big-pill`, `.visual-frame`, `.ai-box`, `.flow-node`, `li`, or inserted block to **Move (`↑` / `↓`)**, **Duplicate (`⧉`)**, or **Delete (`🗑`)**. Blocks hosting live `<canvas>` / `.sim-box` are automatically protected from deletion.
- **`+ Add ▾` menu**: Insert **Image**, **Text Block**, **Card**, **Callout**, **Bullet Point**, or **Formula Box** into the active slide.
- **Images (100% offline)**: Insert via `+ Add ▾ → Insert Image…`, **drag-and-drop** onto a slide, or **`Ctrl+V` paste** screenshots; large images are auto-resized (≤1600 px) and embedded as base64 data URIs. Hover any `<img>` to **Replace**, **Resize (`−` / `+`)**, or **Delete**.
- **SVG labels**: Click any SVG `<text>` in Edit Mode to edit text and font size in a popover.
- **Hybrid Undo/Redo**: Uses non-destructive node/operation actions so interactive `<canvas>`, button, and slider listeners stay alive after undoing edits or deletions.
- **Safe Save/Export**: `Ctrl+S` / `Save` uses File System Access API when supported (falling back to download); `Export` always downloads a clean HTML copy with temporary edit UI stripped while keeping Edit Mode embedded.

## Workflow

### 1. Inject or Update Edit Mode

```bash
python scripts/inject_editor.py path/to/index.html
```

Re-running is idempotent and updates the block between `<!-- ES-EDITOR:START -->` and `<!-- ES-EDITOR:END -->`.

### 2. Design Rules for New Decks

- Place slides inside `.slide` (or `<section data-title="...">`) with clean semantic tags.
- Keep live-updating simulation readouts inside `.readout-bar` or mark non-editable chrome with `data-es-skip="true"`.
- Prefer SVG `<text>` for static diagram labels so users can click to edit them.

### 3. Verify After Injection

1. Confirm zero JS syntax errors and zero console errors on load.
2. Presentation mode shows only a compact bottom-right `✎ Edit` button.
3. Edit Mode shows the centered top bar (`● Edit Mode`, `+ Add ▾`, `Undo`, `Redo`, `Save`, `Export`, `Done`) with zero overlap against the presentation dock.
4. Test adding a card/callout, hovering a block to move/duplicate/delete, undoing deletion, and hovering an image to verify Replace/Resize/Delete toolbar appears.
