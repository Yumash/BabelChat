# FAQ & Troubleshooting

## General

### No new chat?

Check the region and script in Settings. Test shows a local preview. If the screen is black, use borderless mode. If capture is paused, bring the game to the foreground. Reselect the area after changing displays. Choose visible channels in WoW. The app does not open the game process or start a log reader. OCR can miss lines during fast scrolling.

### Only the original appears

Check the language to skip and the online translation setting. Without online access only local matches are translated. MyMemory requires a source language and may skip short ambiguous text. The history view shows the active service and counters. A new selection cannot revoke a request already sent.

### The overlay covers important parts of my screen
- **Drag** the title bar to move it
- **Resize** by dragging the bottom-right corner
- **Minimize** by clicking the minimize button
- The overlay remembers its position and size between sessions

### Clicks go through the overlay to WoW
This is by design — the overlay is click-through so you can play normally. To interact with the overlay, hover over the title bar area.

## Translation Issues

### Messages in my own language are being translated
Check Settings → General → "Your Language". Make sure it's set correctly. BabelChat auto-detects language, but the "your language" setting tells it which to skip.

### Some short messages aren't translated
Messages like "ok", "lol", "kk" are in the skip list — they're universal and don't need translation. Abbreviations like "gg", "ty" come from the phrasebook instead of going to a translation provider.

### Gaming terms and Mythic+

The companion handles some combat phrases locally. Add guild terms to the dictionary in Chat history. The separate addon can show a tooltip in game. Use `/babel off` to turn it off.

During a Mythic+ key or rated PvP the client can give the addon a *secret value* instead of readable chat, so its glossary can go quiet. The companion reads visible pixels separately. This alpha has not been tested in a live key.

## Addon Issues

### "/babel" doesn't work in WoW
1. Check that the addon is enabled: Character select → AddOns → BabelChat
2. Type `/reload` to reload addons
3. Check for Lua errors: `/console scriptErrors 1`

### I upgraded from ChatTranslatorHelper
BabelChat automatically migrates your settings from the old addon. Just install BabelChat and remove the old ChatTranslatorHelper folder from AddOns.
