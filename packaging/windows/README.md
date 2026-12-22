# Windows installer (Inno Setup)

Per-user Setup: companion under `%LOCALAPPDATA%\BabelChat` (no UAC), optional
addon copy into WoW `_retail_` and `_forever_` AddOns folders.

## Local build

1. Build the companion: `pyinstaller build.spec` (after `python tools/fetch_ocr_models.py` if you need bundled models).
2. Stage inputs:

```powershell
New-Item -ItemType Directory -Force dist\installer\addon | Out-Null
Copy-Item dist\BabelChat.exe dist\installer\BabelChat.exe
Copy-Item -Recurse addon\BabelChat dist\installer\addon\BabelChat
```

3. Compile (Inno Setup 6, `iscc` on PATH):

```powershell
iscc /DMyAppVersion=3.5.0-alpha.3 `
  /DStagingDir="$PWD\dist\installer" `
  /DOutputDir="$PWD\dist" `
  packaging\windows\BabelChat.iss
```

Output: `dist\BabelChat-Setup.exe`.

CI does the same steps in `.github/workflows/release.yml`.
