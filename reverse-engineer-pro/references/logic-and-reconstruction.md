# Logic, State Machine & Protocol Reconstruction

Use this guide to turn raw static/dynamic findings into an accurate, verifiable behavioral model and a clean-room implementation.

---

## 1. Extracting Unknown Logic Step-by-Step

Whenever you need to understand "how feature X works":

1. **Identify the Boundary**:
   - **Inputs**: User actions, CLI args, file formats, intent extras, network payloads, environment/config.
   - **Outputs**: UI state changes, files written, DB mutations, network requests, return values.
2. **Trace the Data Flow**:
   - Locate where the input enters (e.g., `onClick`, `ipcMain.handle`, `main()`, HTTP handler).
   - Follow transformations, validations, branches, and error paths.
   - Record every constant, enum, magic number, timeout, retry policy, and edge-case guard with its exact citation.
3. **Model as a State Machine**:
   - List all states (e.g., `Idle -> Loading -> Validating -> Ready | Error`).
   - List events/triggers, guard conditions, and side effects per transition.
4. **Map Persistence & Schemas**:
   - Document SQLite tables, Room entities, JSON config schemas, key-value keys, and migration versions.

---

## 2. Handling Gaps & Obfuscation Honestly

Never fabricate missing logic. Classify every part of the system into one of three buckets:

| Status | Meaning | How to Document |
|---|---|---|
| **CONFIRMED** | Directly observed in decompiled code, DOM/CSS, or runtime trace | Cite `file:line`, class/method, or Evidence ID |
| **INFERRED** | Strongly implied by adjacent code, strings, or observed I/O | Prefix with `[INFERRED]` and state the supporting evidence |
| **UNKNOWN** | Server-side, encrypted, stripped, or unexecuted branch | Prefix with `[UNKNOWN]` and state what would be needed to confirm |

---

## 3. Clean-Room Reconstruction Workflow

1. **Write the Behavioral Spec First**:
   - Data models & schemas
   - State transition table
   - Edge cases & error handling rules
   - UI layout, design tokens, and animation timing (if applicable)
2. **Implement Independently**:
   - Build in the target stack using clean, idiomatic code.
   - Do **not** translate decompiled variable names or copy proprietary assets/strings verbatim.
3. **Verify Parity**:
   - Convert every requirement in the Behavioral Spec into deterministic unit/integration tests (`tdd`).
   - For UIs, run Playwright/Storybook checks comparing layout, states, and accessibility (`axe-core`) against the spec.
