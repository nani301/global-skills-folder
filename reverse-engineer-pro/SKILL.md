---
name: reverse-engineer-pro
description: Comprehensive, evidence-based reverse engineering and clean-room reconstruction skill for authorized targets—covering Android APKs/AABs, Web UIs & animations, Electron/JS/ASAR/Bun/Deno packages, native binaries, .NET/JVM assemblies, and firmware. Use when analyzing shipped artifacts, mapping unknown logic, or rebuilding observable UI/behavior from authorized references.
metadata:
  version: "1.0.0"
  opencode/slash: "true"
---

# Reverse Engineer Pro

Evidence-first reverse engineering, logic mapping, and clean-room reconstruction across mobile, web, desktop, and binary targets.

> [!IMPORTANT]
> **Authorization & Scope Gate**
> - Operate **only** on software, binaries, APKs, or web apps that the user owns, has explicit written permission to inspect, or that are open-source/publicly licensed for study.
> - **Never** bypass authentication, licensing, payments, DRM, anti-tamper, or access controls, and never extract secrets/credentials or generate exploits/malware.
> - For reconstruction, build **original clean-room implementations** from observed behavior and specifications—never copy proprietary source, protected assets, branding, or private data.

## Core Principles

1. **Evidence Over Guessing**: Every claim must cite a concrete source (`file:line`, decompiled class/method, manifest entry, DOM/CSS selector, CDP/Playwright trace, binary offset, or REA Evidence ID). Mark inferences as `[INFERRED]` and gaps as `[UNKNOWN]`.
2. **Copy-First Hygiene**: Always inspect a working copy of any binary, APK, or package—never mutate the original artifact. Use isolated environments/emulators for any authorized dynamic run.
3. **Top-Down Triage Before Deep Decompilation**: Identify the container, runtime, frameworks, entry points, and obfuscation level in 2 minutes before diving into assembly, Smali, or minified bundles.
4. **Clean-Room Separation**: Separate **Analysis** (what the artifact does, backed by evidence) from **Reconstruction** (clean-room spec + original implementation + verification tests).

---

## Step 1: Route the Target

Pick the primary track based on what the user supplied, then load the matching reference doc:

| Target Type | Primary Tools / MCP | Reference Guide |
|---|---|---|
| **Android APK / AAB / XAPK** | `jadx`, `apktool`, `aapt2`, `apkanalyzer`, REA `inspect_android_package` | [android-apk.md](references/android-apk.md) |
| **Web App / UI / Animations** | Playwright, Puppeteer, CDP, `axe-core`, Storybook, Web Animations API | [web-ui-reconstruction.md](references/web-ui-reconstruction.md) |
| **Electron / ASAR / Node / Bun / Deno** | `rea-agents`, `asar`, `strings`, source maps, DevTools | [js-and-packaged-apps.md](references/js-and-packaged-apps.md) |
| **Native Binary / .NET / JVM / Firmware** | Ghidra, `objdump`/`nm`/`strings`, `ilspycmd`, `binwalk`, REA `open_binary` | [native-and-binaries.md](references/native-and-binaries.md) |
| **Any Unknown Logic / Protocol / State Machine** | Control-flow, data-flow, storage & IPC tracing, spec-driven TDD | [logic-and-reconstruction.md](references/logic-and-reconstruction.md) |

If `reverse-engineer-anything` (REA) MCP tools are available in the session, prefer REA's `open_binary`, `inspect_artifact`, `inspect_android_package`, `inspect_managed_artifact`, or `analyze_javascript_application` to produce structured, verifiable Evidence records. Otherwise, use the local CLI toolchains documented in each reference.

---

## Step 2: Universal 5-Phase Workflow

### Phase 1 — Triage & Inventory
1. **Hash & Copy**: Compute SHA-256 of the input artifact and work exclusively on a copy.
2. **Container & Magic Check**: Identify file type (`file`, ZIP/APK/IPA/ASAR/ELF/PE/Mach-O), embedded runtimes (Hermes, Flutter `libapp.so`, Unity `il2cpp`, Electron, PyInstaller), and obfuscation (ProGuard/R8, DexGuard, Webpack/Vite minify, UPX).
3. **Surface Map**: List entry points (`AndroidManifest.xml`, `package.json`, `main` / exports, routes, IPC channels, UI screens).

### Phase 2 — Static Structure & Dependency Mapping
1. **Decompile / Unpack**: Extract readable structure (JADX/Apktool for APK, `asar extract` for Electron, `ilspycmd` for .NET, Ghidra headless for native).
2. **Locate Target Logic**: Search by user-visible strings, UI resource IDs, route names, error messages, API endpoints, or event names rather than reading sequentially.
3. **Map Boundaries**: Separate UI layer, state/domain logic, persistence (SQLite/SharedPreferences/IndexedDB/localStorage), and network/IPC boundaries.

### Phase 3 — Logic, State & Motion Extraction
1. Follow [logic-and-reconstruction.md](references/logic-and-reconstruction.md) to trace inputs -> state transitions -> side effects -> outputs.
2. For UI & animations, capture layout tokens, responsive breakpoints, interaction states, and exact timing/easing curves per [web-ui-reconstruction.md](references/web-ui-reconstruction.md).
3. Explicitly list what cannot be determined statically (server-side logic, encrypted/packed native blobs, stripped symbols).

### Phase 4 — Dynamic Verification (Authorized Only)
1. Only execute or attach instrumentation (Playwright, CDP, authorized emulator/debugger) when static evidence is insufficient and execution is within permission.
2. Record observable inputs/outputs, network schemas, DOM/view hierarchy changes, and animation frames.

### Phase 5 — Clean-Room Specification & Reconstruction
1. Produce an Evidence Report using [report-template.md](references/report-template.md).
2. Write a **Clean-Room Behavioral Spec** (data models, state machine, API contracts, UI tokens, motion spec) with zero copied proprietary code or assets.
3. Implement the original rebuild and verify parity against the spec using automated tests (`tdd`, Playwright visual/behavior assertions, `axe-core`).

---

## Cross-Skill Handoffs

- **Deep Binary / Artifact MCP**: Pair with `reverse-engineer-anything` when REA MCP tools are connected.
- **Web Design & Tokens**: Hand off extracted UI specs to `stitch::extract-design-md`, `modern-web-guidance`, and `frontend-design` / `gemini-frontend-design`.
- **Accessibility Parity**: Run `a11y-debugging` or `scan-code-accessibility-figma` on reconstructed web UIs.
- **Verification**: Use `tdd` and `verification-before-completion` before declaring any reconstructed logic complete.
