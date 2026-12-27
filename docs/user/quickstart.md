# Quick start · 3.5.0-alpha.6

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

[FAQ](faq.md) · [Settings](configuration.md)
