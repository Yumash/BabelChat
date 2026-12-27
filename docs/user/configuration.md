# Configuration

## Settings Dialog

Access via overlay toolbar button or system tray → Settings.

## History and privacy

Open **Settings → Chat history**. Refresh the five-minute counters, search up to 100 messages by channel, player or text, copy an original, or explicitly send it to a selected provider. Quick replies copy English, Russian or Spanish text to your clipboard. Paste and send it yourself. A guild dictionary maps complete messages to a local translation and shows term notes in history. Import a JSON object such as `{"snow":"north tower"}`, review the replacement and apply it.

Windows pauses live capture when the foreground window is not recognised as WoW. Linux cannot check focus. The Windows overlap check samples nine points and cannot catch every notification. OCR can mistake private text for ordinary chat. Recognised whispers are excluded from translation unless separately enabled. Keep sensitive content out of the selected area. Unlabelled wrapped lines may be omitted. There is no automatic log-file fallback.

Online translation sends text to third parties and can cache original text and translations for seven days. Clearing session history leaves the overlay and translation cache intact. Use the separate cache control. In alpha.6, optional OCR diagnostics record the channel and message length in `babelchat_raw.log`. Older raw traces may contain full messages. Never share credentials, configuration backups or raw chat traces.

### Overlay Tab

| Setting | Description |
|---------|-------------|
| Opacity | 20-100% background transparency |
| Font size | 8-20pt |
| Translation ON by default | Start with translation enabled |
| Debug console | Show debug window (for troubleshooting) |
| Write captured chat to a file | Off by default. The file holds the full text of every message the addon delivered, other players' whispers included — turn it on only while investigating something |

### Hotkeys Tab

| Default | Action |
|---------|--------|
| `Ctrl+Shift+T` | Toggle translation ON/OFF |
| `Ctrl+Shift+C` | Translate clipboard content |

Click any hotkey field and press your desired key combination to customize.

## WoW Addon Settings

In WoW: ESC → Interface → AddOns → BabelChat

| Section | Options |
|---------|---------|
| General | Enable/disable dictionary, translation color |
| Categories | 15 toggles for term categories |
| Channels | Which chat channels to translate |
| Language | Which language the gloss is written in. Taken from your WoW client on first run; 14 available |
| Companion | Download link for the OCR overlay. Turn the in-game glossary off while using it |

## Addon Commands

| Command | Description |
|---------|-------------|
| `/babel` | Show help |
| `/babel config` | Open WoW settings panel |
| `/babel on` / `off` | Toggle dictionary translation |
| `/babel test` or `/babel test spellbook port` | Test the glossary in your own chat window |
| `/babel log on` / `off` | Toggle chat file logging |

## config.json

Legacy `channels_*` entries do not filter the screen. Use `share_whispers` for recognised whispers, and control visibility in the WoW chat tab.

All companion app settings are stored in `config.json` (auto-created). You can edit it manually if needed:

```json
{
  "providers": {
    "gigachat": { "authorization_key": "base64 of client_id:client_secret" },
    "mymemory": { "email": "" }
  },
  "translator_priority": "gigachat",
  "capture_source": "ocr",
  "ocr_script": "auto",
  "online": false,
  "share_whispers": false,
  "fallback": false,
  "guild_terms": {},
  "reply_language": "EN",
  "ui_language": "RU",
  "own_language": "RU",
  "target_language": "RU",
  "overlay_opacity": 180,
  "overlay_font_size": 10,
  "hotkey_toggle_translate": "Ctrl+Shift+T",
  "channels_party": true,
  "channels_raid": true,
  "channels_guild": true,
  "channels_say": true,
  "channels_yell": false,
  "channels_whisper": true,
  "channels_instance": true,
  "channels_trade": false,
  "channels_general": false,
  "channels_services": false,
  "channels_lfg": false,
  "channels_custom": false,
  "channels_emote": false,
  "skip_own_messages": true,
  "show_debug_console": false,
  "debug_capture_trace": false
}
```

Credentials live under `providers`, keyed by provider id. Older configs used one
flat field per provider (`deepl_api_key`, `microsoft_api_key`,
`microsoft_region`); those are migrated on load, so an existing file keeps
working and does not need editing by hand.

A backup (`config.json.bak`) is created automatically before every save. Note
that a provider key sits in both files in the clear, so don't attach either to
an issue or paste it into chat.
