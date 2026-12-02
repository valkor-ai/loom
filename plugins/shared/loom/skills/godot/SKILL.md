---
name: godot
description: |
  Build, test, debug, and visually verify Godot projects through Loom.
  Use only when the task explicitly mentions Godot, GDScript, gdUnit, or
  godot-mcp, or when the active workspace contains project.godot. Covers Godot
  project structure, engine APIs, headless checks, gameplay tests, screenshots,
  and handoff evidence. Do not load for unrelated repositories.
---

# Godot Skills for Loom

Loom provides the delivery workflow. These references provide Godot-specific
working knowledge; they do not replace the Godot editor, the Godot runtime, or
the project's own addons.

## Choose the smallest skill

Open the matching entry below relative to this file. Load its supporting
references only when they apply to the current task.

| Task | Skill |
| --- | --- |
| Godot API or GDScript/C# syntax | [godot-api](godot-api/SKILL.md) |
| Parse or compile check | [headless-build](headless-build/SKILL.md) |
| gdUnit4 tests | [gdunit-driver](gdunit-driver/SKILL.md) |
| Live runtime, scene tree, console, or input debugging | [mcp-driver](mcp-driver/SKILL.md) |
| Project layout or `project.godot` settings | [project-scaffold](project-scaffold/SKILL.md) |
| Input actions | [input-mapper](input-mapper/SKILL.md) |
| End-to-end gameplay or UI tests | [godot-e2e](godot-e2e/SKILL.md) |
| Capture a gameplay frame | [screenshot](screenshot/SKILL.md) |
| Inspect a capture for acceptance issues | [visual-qa](visual-qa/SKILL.md) |
| GDScript linting and formatting | [gdtoolkit](gdtoolkit/SKILL.md) |
| Animation, audio, navigation, or particle review | [animation](reviewer/animation/SKILL.md), [audio](reviewer/audio/SKILL.md), [navigation](reviewer/navigation/SKILL.md), [particles](reviewer/particles/SKILL.md) |
| Physics, shader, TileMap, or UI review | [physics](reviewer/physics/SKILL.md), [shader](reviewer/shader/SKILL.md), [TileMap](reviewer/tilemap/SKILL.md), [UI](reviewer/ui/SKILL.md) |

Do not load every reference for every task. Start with `mcp-driver` only when
the problem is runtime-specific; use `headless-build` for syntax and import
failures first.

## Loom delivery loop

For a non-trivial Godot change, route the work through Loom before editing:

```text
@loom plan Add a third-person dog that walks beside the house in the Godot project
@loom continue
```

Keep the Godot project root as the active workspace, with `project.godot` at
the root. Let Loom own the delivery state in `.loom/`; keep screenshots, logs,
and other evidence at the task paths returned by Loom or in the project's
existing evidence directory.

The normal verification order is:

1. Check the Godot version and project structure.
2. Run a headless parse/import check after script or scene edits.
3. Run unit or end-to-end tests when the project has them.
4. Use `godot-mcp` for live behavior and visual inspection.
5. Capture the result and record the evidence in the Loom task handoff.

Specialist reviewers under `reviewer/` run after implementation. Use only the
reviewer that matches the changed Godot subsystem; they supplement Loom review
with engine-specific gotchas and do not replace the Loom review or repair loop.

## Runtime requirements

The skills use `GODOT_PATH` when Godot is not on `PATH`:

```bash
export GODOT_PATH="/Applications/Godot.app/Contents/MacOS/Godot"
"$GODOT_PATH" --version
```

On macOS, the app may live anywhere. Point `GODOT_PATH` at the executable
inside the app bundle, not at the `.app` directory itself. For a standard PATH
installation, `godot` is also accepted.

`godot-mcp` is a separate MCP server. Register it as `godot` in the active
coding agent before using `mcp-driver`; Loom's own MCP server does not provide
Godot runtime tools.
