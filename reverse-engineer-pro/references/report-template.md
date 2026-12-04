# Reverse Engineering & Reconstruction Report Template

Use this structure when delivering findings to the user.

---

## 1. Target & Scope
- **Artifact / URL**: `<name, version, SHA-256 or authorized URL>`
- **Authorization Basis**: `<owned / open-source / permitted evaluation>`
- **Objective**: `<specific question, logic trace, or clean-room rebuild goal>`

## 2. Stack & Architecture Summary
- **Runtime / Framework**: `<e.g., Android Kotlin + Compose, Electron + React, .NET 8, Native ELF>`
- **Entry Points**: `<Manifest launcher, main.js, main(), routes>`
- **Obfuscation / Packaging**: `<none / R8 / minified / stripped / packed>`

## 3. Confirmed Findings (With Evidence)
- **Finding 1**: `<behavior or structure>` — Evidence: `<file:line | class.method | selector | offset>`
- **Finding 2**: `<behavior or structure>` — Evidence: `<citation>`

## 4. Extracted Logic / State / UI Spec
- **Data Models & Persistence**: `<schemas, keys, formats>`
- **State Machine / Control Flow**: `<states, transitions, guards, error paths>`
- **UI & Motion Spec** *(if applicable)*: `<tokens, breakpoints, interaction states, animation timings/easings>`

## 5. Inferences & Unknowns
- `[INFERRED]` `<claim + supporting evidence>`
- `[UNKNOWN]` `<gap + why it could not be observed (e.g., server-side, native/stripped, unexecuted)>`

## 6. Clean-Room Reconstruction & Verification Plan
- **Recommended Path**: `<official source / plugin API / clean-room rebuild>`
- **Verification**: `<unit tests, Playwright visual/state checks, axe-core a11y checks>`
