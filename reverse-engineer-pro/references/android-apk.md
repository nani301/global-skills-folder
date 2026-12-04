# Android APK / AAB Reverse Engineering

Use this guide when inspecting an authorized Android `.apk`, `.aab`, or `.xapk` to understand app architecture, screen flows, business logic, local persistence, or native JNI boundaries.

---

## 1. Quick Triage (First 2 Minutes)

Work on a copy of the APK. Identify the package, SDK versions, components, and tech stack before decompiling everything:

```powershell
# Basic metadata & permissions (requires Android SDK build-tools)
aapt2 dump badging copy.apk
aapt2 dump permissions copy.apk

# List archive contents to detect framework
tar -tf copy.apk | Select-String -Pattern "classes.*\.dex|libapp\.so|libflutter\.so|index\.android\.bundle|libil2cpp\.so|libreactnativejni\.so|assets/www"
```

### Framework Detection Matrix

| Artifact Found in APK | Stack | Primary Analysis Target |
|---|---|---|
| `classes.dex` only (no cross-platform libs) | Native Java / Kotlin | `jadx` decompiled Java/Kotlin + `res/` |
| `assets/index.android.bundle` or Hermes bytecode | React Native | `hermes-dec` / `hbctool` or JS bundle beautifier |
| `lib/<abi>/libflutter.so` + `libapp.so` | Flutter (Dart AOT) | `blutter` / `reFlutter` (authorized lab) + `strings` on `libapp.so` |
| `lib/<abi>/libil2cpp.so` + `global-metadata.dat` | Unity (IL2CPP) | `Il2CppDumper` -> dummy DLLs + Ghidra |
| `assets/www/` or `assets/public/` | Capacitor / Cordova / Ionic | Standard HTML/JS/CSS bundle analysis |
| `assemblies/*.dll` | Xamarin / .NET MAUI | `ilspycmd` on extracted DLLs |

---

## 2. Static Decompilation & Resource Inspection

### A. JADX (Java / Kotlin Logic)
```powershell
# Decompile to a clean output folder (skip resources if only tracing code)
jadx -d ./out_jadx --deobf copy.apk
```
- **Start at `AndroidManifest.xml`**: Find `LAUNCHER` activity, exported activities/services/receivers/providers, deep links (`<intent-filter>`), and `Application` subclass (`android:name`).
- **Obfuscation handling**: If classes/methods are `a.b.c`, trace via:
  1. **Resource IDs**: Match layout XML IDs (`R.id.btn_submit` -> hex ID in `res/values/public.xml` -> grep hex ID in `out_jadx/sources/`).
  2. **Log tags & strings**: Search unique UI strings, analytics event names, or `Log.d("Tag", ...)` literals.
  3. **Framework anchors**: Subclasses of `ViewModel`, `Fragment`, `RecyclerView.Adapter`, `RoomDatabase`, `Retrofit` interfaces (`@GET`, `@POST`), or Compose `@Composable` functions.

### B. Apktool (Resources, Manifest & Smali)
```powershell
apktool d copy.apk -o ./out_apktool
```
- Inspect `res/layout/*.xml`, `res/navigation/*.xml` (screen flow graph), `res/values/strings.xml`, and `res/xml/network_security_config.xml`.
- Smali (`out_apktool/smali*/`) is the ground truth whenever JADX fails to decompile a method cleanly.

### C. REA MCP (When Connected)
- Use `open_binary` on `copy.apk` for archive member inventory + hashes.
- Use `inspect_android_package` for structured class/method/reference evidence.

---

## 3. Tracing Specific Logic in APKs

- **Screen Flow**: `AndroidManifest.xml` -> `MainActivity` -> `NavGraph` (`res/navigation/`) or `startActivity(Intent)` / Compose `NavHost` routes.
- **Local Persistence**: Search for `SharedPreferences`, `DataStore`, `RoomDatabase` (`@Entity`, `@Dao`), `SQLiteOpenHelper`, or `FileOutputStream` / `getFilesDir()`.
- **Network & API Contracts**: Search for `Retrofit` annotations, `OkHttpClient`, `HttpURLConnection`, `Ktor`, or `GraphQL` queries; extract DTO classes and base URLs.
- **Native JNI (`.so` libraries)**: Search Java/Kotlin for `System.loadLibrary("...")` and `external fun` / `native ` declarations. Match `Java_<pkg>_<Class>_<method>` exports in `lib/<abi>/lib*.so` using `nm -D` or Ghidra (see [native-and-binaries.md](native-and-binaries.md)).

---

## 4. Authorized Modification & Rebuild Constraints

- Prefer modifying **official source code** or **official plugin/mod APIs** if available.
- If rebuilding a permitted APK via `apktool b ./out_apktool -o rebuilt.apk`:
  1. Align with `zipalign -p 4 rebuilt.apk aligned.apk`.
  2. Sign with your own debug/test keystore via `apksigner sign` (it will **not** have the original developer's signing key, so it cannot upgrade over an official install without uninstalling first).
  3. Test only in an isolated emulator or test device.
- **Never** modify an APK to bypass licensing, in-app purchases, authentication, SSL pinning for unauthorized interception, or online game integrity.
