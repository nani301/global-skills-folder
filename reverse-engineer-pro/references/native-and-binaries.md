# Native Binaries, Managed Assemblies & Firmware

Use this guide for authorized inspection of native executables (`PE`/`.exe`/`.dll`, `ELF`, `Mach-O`), managed `.NET`/JVM binaries, and firmware images.

---

## 1. Non-Destructive First Pass

Before launching a heavy disassembler, gather metadata and symbol clues:

```powershell
# Identify format, architecture, and compiler/packer clues
file target_bin
# Extract printable ASCII/UTF-16 strings (filter for paths, errors, URLs, class names)
strings -n 6 target_bin | Select-String -Pattern "Error|http|version|config|json|sqlite"
```

- **PE (Windows)**: `dumpbin /headers /imports /exports target.exe` (or `llvm-readobj` / `pefile` in Python).
- **ELF (Linux/Android `.so`)**: `readelf -h -d -s target.so` and `nm -D target.so`.
- **Mach-O (macOS/iOS)**: `otool -L target`, `nm -gU target`, `codesign -dv target`.
- **REA MCP**: Use `open_binary` -> `inspect_artifact` for structured section, import/export, and string Evidence.

---

## 2. Managed Assemblies (.NET & JVM)

### .NET (`PE/CLI` `.dll` / `.exe`)
- Use REA `inspect_managed_artifact` or `ilspycmd`:
  ```powershell
  ilspycmd -p -o ./decompiled_cs target.dll
  ```
- Inspect namespaces, interfaces, `async` state machines, `System.Text.Json` / `Newtonsoft` DTOs, and P/Invoke (`[DllImport]`) native boundaries.

### JVM (`.jar` / `.war` / `.class`)
- Use `javap -c -p ClassName.class` for quick bytecode checks or `jadx` / `cfr` for full Java recovery.

---

## 3. Native Disassembly & Decompilation (Ghidra / IDA / Binary Ninja)

When symbols are stripped or logic is compiled C/C++/Rust/Go:
1. **Anchor on Imports & Strings**: Cross-reference (`XREF`) error strings, format strings (`%s`, `{}`), file paths, or OS API calls (`CreateFileW`, `sqlite3_open`, `open`, `send`) to locate the exact functions of interest.
2. **Recover Data Structures**: Identify struct sizes from `malloc`/`calloc`/`new` call sites and field offsets (`[reg + 0x18]`).
3. **Go & Rust Binaries**:
   - **Go**: Look for `.gopclntab` to recover function names and types even in stripped binaries.
   - **Rust**: Look for panic strings (`src/.../*.rs:line:col`) which reveal module paths and source structure.
4. **Headless Ghidra**: Use `analyzeHeadless` with a focused script to export call graphs, strings, and decompiled functions for target addresses rather than manually browsing thousands of functions.

---

## 4. Firmware & Embedded Images

- **UEFI / NVAR**: Inspect with REA `inspect_artifact`.
- **Flash Dumps / Router / IoT Images**: Scan with `binwalk` or `unblob` into a clean, dedicated output directory to identify filesystems (SquashFS, JFFS2, UBIFS, CramFS) and compressed kernels.
- **ESP32 (`0xE9` magic)**: Inspect image headers and partition tables before extracting application segments.
