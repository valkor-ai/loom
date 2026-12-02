---
name: threejs
description: |
  Build, debug, and verify Three.js browser games through Loom. Use only when
  the request mentions Three.js, React Three Fiber, WebGL game work, or the
  active workspace declares a three, @react-three/fiber, or @react-three/drei
  dependency. Do not load for unrelated web projects.
---

# Three.js Skills for Loom

Loom owns delivery state, task planning, repair, and handoff. Start non-trivial
work through `@loom plan`; treat the specialist skills below as technical and
verification guidance, not as an alternative workflow.

## Choose the smallest skill

Open the matching entry below relative to this file. Load its supporting
references only when they apply to the current task.

| Work | Skill |
| --- | --- |
| Build, substantially upgrade, or finish a whole game | [threejs-game-director](threejs-game-director/SKILL.md) |
| Game design, core loop, input, camera, physics, or game feel | [threejs-gameplay-systems](threejs-gameplay-systems/SKILL.md) |
| Models, materials, shaders, lighting, or render quality | [threejs-aaa-graphics-builder](threejs-aaa-graphics-builder/SKILL.md) |
| HUDs, menus, overlays, touch controls, or responsive game UI | [threejs-game-ui-designer](threejs-game-ui-designer/SKILL.md) |
| Blank canvas, runtime errors, asset loading, input, or performance | [threejs-debug-profiler](threejs-debug-profiler/SKILL.md) |
| Playtesting, screenshots, canvas diagnostics, or release checks | [threejs-qa-release](threejs-qa-release/SKILL.md) |
| Explicit 3D, image, or audio asset generation | [threejs-3d-generator](threejs-3d-generator/SKILL.md), [threejs-image-generator](threejs-image-generator/SKILL.md), or [threejs-audio-generator](threejs-audio-generator/SKILL.md) |

Do not load every specialist for a small fix. Browser games with visual or
interactive acceptance criteria should finish with the relevant browser
evidence recorded in the Loom task result.

For a complete game, the director coordinates the relevant technical skills.
For a focused change, use the matching specialist directly. Loom remains the
delivery authority in either case.

## Delivery loop

For a new game or a substantial change, begin in the project root:

```text
@loom plan Build a Three.js game with a playable movement loop and verified browser controls
@loom continue
```

Run the project's build and focused behavior checks first. Use canvas
inspection, screenshots, or playtests only when they are relevant to the task.
When a specialist skill recommends a workflow that conflicts with a Loom MCP
request, follow the MCP request.

## Third-party material

The specialist skill directories were imported from an MIT-licensed upstream
skill pack. Its license is retained in `UPSTREAM_LICENSE`.
