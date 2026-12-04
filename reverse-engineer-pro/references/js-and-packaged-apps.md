# Electron, ASAR, Node, Bun & Deno Apps

Use this guide for authorized inspection of packaged JavaScript/TypeScript desktop and CLI applications.

---

## 1. Electron & ASAR Packages

### Locate the Application Layer
- **Windows**: `<AppDir>\resources\app.asar` (and optional `app.asar.unpacked\`)
- **macOS**: `<App>.app/Contents/Resources/app.asar`
- **Linux**: `/opt/<App>/resources/app.asar`

### Inspect & Extract
```powershell
# With REA CLI (no MCP required)
npx -y rea-agents@latest analyze-javascript-application "C:\path\to\app.asar" --json

# Or unpack with @electron/asar to a working directory
npx -y @electron/asar extract "C:\path\to\app.asar" ./unpacked_app
```

### Architecture Mapping Checklist
1. **`package.json`**: Check `main` entry point, `dependencies`, and Electron/framework versions.
2. **Main Process**: Trace `BrowserWindow` creation, `webPreferences` (`preload`, `contextIsolation`, `nodeIntegration`), app menus, tray, auto-updater config, and file/OS integrations.
3. **Preload & IPC Boundary**: Search for `contextBridge.exposeInMainWorld`, `ipcMain.handle`, `ipcMain.on`, and `ipcRenderer.invoke` to map every capability exposed to the renderer.
4. **Renderer UI**: Inspect `dist/` or `build/` HTML/JS/CSS; check for `.map` source maps (if present, they reveal original module names and component structure).
5. **Native Addons**: Check `app.asar.unpacked/` for `.node` native C++ N-API modules; analyze those via [native-and-binaries.md](native-and-binaries.md).

---

## 2. Minified / Bundled JavaScript Recovery

When source maps are absent:
1. Format/beautify targeted chunks (avoid formatting massive vendor bundles wholesale—filter by unique strings or route names first).
2. Identify bundler signatures:
   - **Webpack**: `__webpack_require__`, `webpackChunk*`
   - **Vite / Rollup**: ES module imports, `__vitePreload`
   - **esbuild**: `__toESM`, `__commonJS`
3. Recover domain models by searching for:
   - API route strings (`/api/v1/...`, GraphQL operation names)
   - Store/state actions (Redux action types, Zustand stores, Pinia/MobX names)
   - Validation schemas (Zod, Yup, Joi error messages)

---

## 3. Standalone JS Runtimes (Bun, Deno, Node SEA, PyInstaller)

- **Bun (`bun build --compile`)**: Embedded module graph lives inside the executable. Use REA `open_binary` -> `inspect_artifact` to list and extract stored JS modules.
- **Deno (`deno compile`)**: Embedded virtual filesystem holds source/assets. Use REA `open_binary` -> `inspect_artifact` to inspect stored modules.
- **PyInstaller (`.exe` / ELF)**: The native prefix is just the bootloader; the Python bytecode/PYZ archive is in the `CArchive` overlay. Inspect with `pyinstxtractor` + `uncompyle6`/`pycdc` (version-dependent) or REA `open_binary`.
