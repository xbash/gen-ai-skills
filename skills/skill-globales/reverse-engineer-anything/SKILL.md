---
name: reverse-engineer-anything
description: Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA, and build agent environments (AgentEnv bundles) of web applications from a live instance or a capture. Use shipped-artifact or requested runtime evidence to explain features, compare versions, decompile code, or guide a reconstruction. Skip REA for ordinary source-repository architecture analysis.
---

# REA

REA (Reverse Engineer Anything) is the external tool server this skill drives;
its tools, such as `close_binary`, exist only once the client has it connected.

Use REA when a claim depends on a shipped binary or package, decompilation,
requested runtime evidence, or comparison with behavior not established by
available source. For ordinary analysis of a complete source repository, use
normal repository tools and do not run REA readiness or provider commands.

## Route by need

Read the matching file in full before acting. Paths are relative to this skill.

| Need | Read |
|---|---|
| Before the first REA tool call, when REA tools may not be available, or after a tool failure | [references/connect-only-when-needed.md](references/connect-only-when-needed.md) |
| Choose the first tool for a given target type | [references/route-the-target.md](references/route-the-target.md) |
| Keep results small and page evidence | [references/work-summary-first.md](references/work-summary-first.md) |
| A request that spans several features or subsystems | [references/plan-broader-investigations.md](references/plan-broader-investigations.md) |
| Native binaries, managed assemblies, packages, and extraction | [references/native-and-artifacts.md](references/native-and-artifacts.md) |
| Offline metadata of a specific format (Apple resources, Go, Rust, PE/ELF tables, crash reports, pyc, BEAM, SQLite, WASM, APK signatures) | [references/offline-artifact-formats.md](references/offline-artifact-formats.md) |
| ASARs, extracted JavaScript, feature tracing, and version comparison | [references/javascript-applications.md](references/javascript-applications.md) |
| Android APK declarations, classes, methods, and static references | [references/android-applications.md](references/android-applications.md) |
| Native instrumentation, debugger and process capture; browser/Electron observation; static/runtime comparison | [references/runtime-observation.md](references/runtime-observation.md) |
| Evidence paging, comparisons, residual unknowns, and verification | [references/evidence-workflows.md](references/evidence-workflows.md) |
| Agent environments (AgentEnv bundles) of a web application, from a live instance or a HAR | [references/environments.md](references/environments.md) |

## Finish the task

Close an opened native session with `close_binary` when the investigation is
complete. When the user asks to build something, use normal coding tools and
separate observed behavior from design choices.

## Output

- **Answer:** the finding in plain language, in one paragraph.
- **Evidence:** each claim tied to returned evidence (tool, target, ID or offset).
- **Unknowns:** what the evidence does not establish.
- **Next step:** the smallest call or check that would resolve the main unknown.
