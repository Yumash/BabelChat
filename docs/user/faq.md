# FAQ & Troubleshooting

## General

### Does BabelChat need Administrator privileges?

Screen capture works with a normal user account.

### Is this safe? Will I get banned?
Only Blizzard can answer questions about its policies. This version captures the selected screen area with OCR and shows results in the companion overlay.

### Why not just read the chat log file?

The companion uses OCR for live chat. It can read `WoWChatLog.txt` as a fallback if chat logging is enabled. WoW can take several minutes to write messages to that file.

### Why does translation take 0.5-2 seconds?
The original message appears **instantly**. The delay is the round trip to
whichever provider you configured. Common phrases (gg, ty, brb, hello) and
glossary terms resolve instantly from data that ships with the app — no network
call at all.

### Which provider should I use?
Whichever you can actually sign up for. **GigaChat** is the default because it
is free for individuals, needs only a Sber ID rather than a card, and works from
Russia without a VPN. **MyMemory** needs no account whatsoever and is always
available as a fallback, so translation works before you configure anything.
DeepL gives the best quality but asks for a card to verify identity; Microsoft
Translator is free but needs an Azure account.

### How many messages can I translate for free?
Depends on the provider: GigaChat gives 1M tokens a year, DeepL 500,000
characters a month (roughly 10,000 messages), Microsoft 2M characters a month,
MyMemory 5,000 words a day — 50,000 if you enter an email. If one runs out, the
next configured provider is tried automatically.

### Can I use more than one provider at once?
Yes, and it is the point of the "Preferred" setting. The preferred one is tried
first; if it fails or hits its quota, the others are tried in turn rather than
the message being dropped.

## Overlay Issues

### The overlay is empty / no messages appear
1. Confirm that screen capture is enabled and the chosen area contains WoW chat.
2. Move the overlay outside the capture area and send or wait for a fresh line.
3. If prompted on Wayland, allow the desktop to share the screen.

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

### Translation quality is bad for gaming terms
The built-in glossary handles common terms (dps, lfm, wts) without a network
call. When a provider mistranslates gaming jargon, it is because the model has
no WoW context; BabelChat sends a context hint with each request, but complex
jargon may still come back imperfect.

The addon also marks terms directly in the chat frame — in `wts bis ring 500k`
the words `wts` and `bis` are tinted, and pointing at one (or clicking it) shows
what it means. The line itself is not changed. That works with no companion app
and no key at all. It stays quiet while the
companion is running, so the same message isn't answered twice in different
words — tick "always show the gloss" in `/babel config` if you want both.

## Connection Issues

### "WoW: Searching..." in the overlay

The companion is waiting for its first readable OCR frame. Check the selected chat region, keep the overlay outside it, and confirm any desktop screen-sharing prompt.

### Chat stops being translated inside a Mythic+ key

This is the game, not the addon. From Midnight on, while a keystone is running
Blizzard hands chat text to addons as a *secret value*: it looks like a string
and raises an error the moment anything reads it. No addon can read chat during a
key — BabelChat included, and every other chat addon too.

The overlay says so rather than looking broken, and translation comes back by
itself when the key ends. Raids, dungeons without a key, and everything outside a
run are unaffected. The same applies inside a rated PvP match.

### BabelChat can't find WoW
Make sure WoW is running before BabelChat tries to connect. The app will keep trying every 5 seconds.

## Addon Issues

### "/babel" doesn't work in WoW
1. Check that the addon is enabled: Character select → AddOns → BabelChat
2. Type `/reload` to reload addons
3. Check for Lua errors: `/console scriptErrors 1`

### I upgraded from ChatTranslatorHelper
BabelChat automatically migrates your settings from the old addon. Just install BabelChat and remove the old ChatTranslatorHelper folder from AddOns.
