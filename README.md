![BabelChat](https://github.com/Yumash/BabelChat/raw/main/assets/icon.png)

# BabelChat

**Break the language barrier in World of Warcraft**  
Real-time chat translation with a smart overlay — companion app + WoW addon

[Русская версия](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/README_ru.md) | [Versión en español](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/README_es.md)

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/Yumash/BabelChat/blob/main/LICENSE) [![Python](https://img.shields.io/badge/Python-3.12+-yellow.svg)](https://python.org) [![Release](https://img.shields.io/github/v/release/Yumash/BabelChat?include_prereleases)](https://github.com/Yumash/BabelChat/releases) [![CurseForge](https://img.shields.io/curseforge/dt/1491616?logo=curseforge&logoColor=white&label=CurseForge&color=F16436)](https://www.curseforge.com/wow/addons/babelchat) [![Wago](https://img.shields.io/badge/Wago-Addons-C1272D?logo=wago&logoColor=white)](https://addons.wago.io/addons/96d2BEGO)

---

![BabelChat Demo](https://github.com/Yumash/BabelChat/raw/main/assets/demo.webp)

*The overlay opens, collapses, gets dragged around, and English turns into Russian — while the addon glosses the same line in chat underneath. [Full quality](https://github.com/Yumash/BabelChat/raw/main/assets/demo.mp4).*

## Quick start · 3.5.0-alpha.6

> **Experimental. No live in-game acceptance.** Start with a non-sensitive chat tab. The companion reads pixels. The optional addon provides a separate in-game glossary.

1. Download [the alpha](https://github.com/Yumash/BabelChat/releases/tag/v3.5.0-alpha.6). Windows users can run `BabelChat-Setup.exe` or unpack `BabelChat.zip`. On Linux choose the AppImage, DEB or RPM for your system.
2. Open WoW in windowed or borderless mode. Make a separate chat tab for the channels you want. Hide whispers and keep notifications and the overlay away from this area.
3. Start BabelChat. In the wizard select your interface language and draw a tight box around chat. Choose the script you see in the game. Use East Slavic for Cyrillic. Test the area and check the recognised lines. On Wayland approve the desktop screen-share prompt.
4. Local mode translates known phrases and commands. For full sentences enable online translation, then select MyMemory without a key or configure GigaChat, DeepL or Microsoft. Fallback to other providers is optional.
5. Pick the language to skip, the target for incoming messages and the reply language. Check the setup summary. Return to WoW and wait for a **new** message. Existing lines are shown as context. With a Russian target, try `kick next` or `don't pull`.

Upgrading? Check the source settings. Existing language choices are preserved and online translation starts off. If English is being skipped, change the language you understand.

## History and privacy

Open **Settings → Chat history**. Refresh the five-minute counters, search up to 100 messages by channel, player or text, copy an original, or explicitly send it to a selected provider. Quick replies copy English, Russian or Spanish text to your clipboard. Paste and send it yourself. A guild dictionary maps complete messages to a local translation and shows term notes in history. Import a JSON object such as `{"snow":"north tower"}`, review the replacement and apply it.

Windows pauses live capture when the foreground window is not recognised as WoW. Linux cannot check focus. The Windows overlap check samples nine points and cannot catch every notification. OCR can mistake private text for ordinary chat. Recognised whispers are excluded from translation unless separately enabled. Keep sensitive content out of the selected area. Unlabelled wrapped lines may be omitted. There is no automatic log-file fallback.

Online translation sends text to third parties and can cache original text and translations for seven days. Clearing session history leaves the overlay and translation cache intact. Use the separate cache control. In alpha.6, optional OCR diagnostics record the channel and message length in `babelchat_raw.log`. Older raw traces may contain full messages. Never share credentials, configuration backups or raw chat traces.

### From Source (Windows)

```bash
git clone --branch v3.5.0-alpha.6 https://github.com/Yumash/BabelChat.git
cd BabelChat
pip install -r requirements.txt
python -m app.main
```

### From Source (Linux)

Install GTK 4, PyGObject, Cairo and gtk4-layer-shell with its GObject typelib. Wayland capture also needs PipeWire, a screen sharing portal and GStreamer with pipewiresrc. A source build can download missing OCR models on first use even with online translation disabled.

```bash
git clone --branch v3.5.0-alpha.6 https://github.com/Yumash/BabelChat.git
cd BabelChat
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main_gtk
```

The companion reads the chat area selected in its settings. In-game glossary
settings and the download link are available in `/babel config`.

### WoW Addon (Manual)

Copy `addon/BabelChat/` to `World of Warcraft/_retail_/Interface/AddOns/BabelChat/`

## WoW Glossary

BabelChat includes a dictionary of **438 gaming terms** in **14 languages**, organized by category:

| Category        | Examples                             | Count |
| --------------- | ------------------------------------ | ----- |
| Social          | ty, thx, np, gj, lol, gg, brb, omw   | 83    |
| Raid & Dungeon  | trash, wipe, nerf, ninja, boe, cd    | 63    |
| Classes & Specs | warrior, dk, ret, bm, disc, resto    | 59    |
| Slang           | glhf, copium, pug, brez, kite, diff  | 51    |
| Combat          | aggro, aoe, cc, dps, heal, tank, dot | 39    |
| Groups          | lfm, lf1m, lf2m, premade             | 36    |
| Endgame         | delve, keystone, affix, warband, ksm | 26    |
| Stats           | hp, mana, crit, haste, mastery       | 25    |
| Professions     | jc, bs, enchant, herb, alch, tailor  | 17    |
| Status          | afk, oom, brb, omw                   | 14    |
| Roles           | tank, healer, dps                    | 11    |
| Trade           | wtb, wts, wtt, cod, mats, bis        | 9     |
| Guild           | gm, officer, recruit, gbank          | 5     |

Two more categories have no data file of their own: zone names and item-set
names come from LibBabble, and each has its own toggle in the addon's options.

Terms the dictionary knows are highlighted in the chat line — at most three per
line, the first three in the message. The line keeps its own words: the meaning
is on the tooltip when you point at a term (or click it), so nothing is written
after what the player typed, and copy-chat gives exactly that. Switch off the
in-game glossary with `/babel off` while using the overlay.

### Contributing terms

Adding a new term is simple. Edit the relevant `addon/BabelChat/Data/*.lua` file:

```lua
["newterm"] = {
    enUS = "English translation",
    esES = "Traducción española",
    ruRU = "Русский перевод",
    deDE = "Deutsche Übersetzung",
    frFR = "Traduction française",
    -- ... (14 languages total)
},
```

## Tech Stack

| Component          | Technology                                                                 |
| ------------------ | -------------------------------------------------------------------------- |
| App                | Python 3.12, PyQt6 (Windows) / GTK4 + layer-shell (Linux)                  |
| OCR                | RapidOCR and screen capture on Windows and Linux |
| Language Detection | lingua-py (offline)                                                        |
| Translation        | GigaChat, MyMemory, DeepL, Microsoft — tried in that order                 |
| Cache              | SQLite + LRU                                                               |
| Build              | PyInstaller → .exe (Windows) / AppImage, .deb, .rpm (Linux)                |
| Addon              | Lua 5.1, WoW API                                                           |
| Tests              | 1146 tests (pytest)                                                         |

## Development

```bash
python -m app.main        # Run (Windows)
python -m app.main_gtk    # Run (Linux)
pytest                    # Test
ruff check .              # Lint

# Build binaries
pyinstaller build.spec          # Windows .exe
pyinstaller build-linux.spec    # Linux binary
```

## Support the Project

This project is a collaboration between three authors:

| Component                                                                | Author              | Support                                                 |
| ------------------------------------------------------------------------ | ------------------- | ------------------------------------------------------- |
| **Glossary origins** — 314 of the 438 terms, and the idea of glossing chat in-game | **Pirson**          | [Buy Me a Coffee](https://buymeacoffee.com/franciscorb) |
| **Companion App** — overlay, translation providers, OCR, streaming | **Andrey Yumashev** | [Donate](https://yumatech.ru/donate/)               |

## Documentation

- **[User Guide](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/docs/user/README.md)** — quick start, configuration, FAQ
- **[Technical Docs](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/docs/tech/README.md)** — architecture, OCR, pipeline, addon internals

## Acknowledgements

- **[WoW Translator](https://www.curseforge.com/wow/addons/wow-translator)** by **Pirson** (MIT License) — WoW term glossary in 14 languages. BabelChat's dictionary is based on this addon's data.

## Authors

- **Andrey Yumashev** — [@Yumash](https://github.com/Yumash) — companion app, overlay, OCR
- **Pirson** — [CurseForge](https://www.curseforge.com/wow/addons/wow-translator) — WoW dictionary engine and data
- **AhegaoZKun** — [@AhegaoZKun](https://github.com/AhegaoZKun) — Linux/Wayland support, Rust memory scanners, Microsoft Translator backend
- **Claude** (Anthropic) — AI co-author


## Support the work

BabelChat is free and stays free. If it saved you a pug, this is where
support goes — it pays for the translation allowances the free tiers do not
cover and for the time.

[**Support with a card — SBP, Visa, Mastercard**](https://pay.cloudtips.ru/p/ea5537e6)

| | |
| --- | --- |
| USDT TRC20 | `TGaUz963ZaCoHrfoDDgy1sCvSrK1wsZvcx` |
| BTC | `1BkYvFT8iBVG3GfTqkR2aBkABNkTrhYuja` |
| TON | `UQDFaHBN1pcQZ7_9-w1E_hS_JNfGf3d0flS_467w7LOQ7xbK` |

## License

[MIT License](https://github.com/Yumash/BabelChat/blob/main/LICENSE)
