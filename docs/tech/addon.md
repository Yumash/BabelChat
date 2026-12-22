# WoW Addon Internals

## Structure

```
addon/BabelChat/
├── BabelChat.toc       # Manifest: version, load order, SavedVariables
├── Core.lua            # Initialization, defaults, migration, chat filter
├── Commands.lua        # Slash commands, self test, first-run welcome frame
├── DictEngine.lua      # Dictionary engine: marks known terms in a chat line
├── GlossTooltip.lua    # Answers the mark: the term's meaning on hover or click
├── ChatLog.lua         # Optional chat log flushing
├── Config.lua          # Settings UI panel (Interface > AddOns > BabelChat)
├── Locales.lua         # UI strings (EN, RU, ES)
├── Data/               # 13 dictionary files (438 terms × 14 languages)
├── Libs/               # Embedded libraries (LibStub, LibBabble, LibDBIcon, etc.)
└── img/icon.tga        # Addon icon (128x128 TGA, tools/make_addon_icon.py)
```

`Commands.lua` was split out of `Core.lua`, which exists to wire the addon
together at load and had stopped looking like it. The TOC load order matters in
one place beyond the usual: every `Data/*.lua` file must be listed before
`DictEngine.lua`, because `RebuildMasterDict` indexes them at load time and a
data file listed after the engine contributes nothing.

## Chat Filter (Core.lua)

The addon uses standard chat event filters to mark known glossary terms when
its glossary and the chat channel are enabled. The filter guards dictionary
lookup with `pcall` so unavailable chat arguments leave the line unchanged.

## Dictionary Engine (DictEngine.lua)

Based on Pirson's WoW Translator (MIT License), rewritten twice for v2 and v3:

- **The line keeps its words.** A known term is tinted in the gloss colour and
  wrapped in a link of the addon's own: `|cff808080|Hbabel:lfm|hLFM|h|r`.
  Nothing is written into the message. Two earlier shapes did write into it —
  a second line under the message, and then a list of `term = translation` pairs
  after it — and both read as part of the message, to the player and to
  the screen-reading companion, which recognises pixels.
- **The colour around a mark is given back.** A mark closes with `|r`, so the
  codes that were open around the term are written back after it; otherwise a
  coloured message went grey after its first marked word.
- **At most three distinct terms per line**, the first three in the message,
  each at every place it appears. A term that only shows up after three others
  is left alone.
- **Quiet when the companion is running** (`mode = "auto"`): otherwise both
  answer the same message, in different words.
- **Hyperlink-aware**: skips `|H...|h` and `|cff...|r` blocks, including the
  named colour form.
- **UTF-8 aware boundaries**: guillemets, the em dash and the non-breaking space
  are punctuation, not letters, and the Cyrillic block is case-folded by hand
  since Lua's `string.lower` is ASCII-only.
- **Overlap guard**: matched ranges tracked, no double translations.
- **Multi-word priority**: longest phrases matched first, looked up from the
  trimmed word so punctuation cannot downgrade a phrase to its first word.
- **13 categories**: Social, Classes, Combat, Raid, Groups, Stats, Professions,
  Trade, Status, Guild, Roles, Slang, Endgame — plus zone and item-set names
  from LibBabble.

## Tooltip (GlossTooltip.lua)

The link a mark carries is `babel:<key>`, where `key` is the lower-cased
dictionary key. `LookupTerm(key)` turns it back into the translation and, when
it spells the term out, the English cell; a key the dictionary no longer has —
a category switched off after the line was written — resolves to nothing.

The hooks are hung once, from the login handler in `Core.lua`:

- `ChatFrame_OnHyperlinkShow` (a click): on every client that has it.
- `ChatFrame_OnHyperlinkEnter` / `ChatFrame_OnHyperlinkLeave` (hover): hooked
  where FrameXML has them. Where it does not, the same two scripts are hooked on
  each chat frame instead, with `pcall` around `HookScript`.

A link that is not ours shows nothing and hides nothing: an item under the
cursor keeps its own tooltip. What a green test run cannot say is which of
these a given client answers — that is confirmed in game.

## Config UI (Config.lua)

WoW settings panel, six sections in this order:

1. **General** — enable/disable, an "always gloss" checkbox (it sets
   `dict.mode` to `always` instead of `auto`, so the gloss keeps printing while
   the companion app is running), and the gloss colour picker
2. **Categories** — 15 checkboxes: the 13 dictionary categories, each labelled
   with its own entry count, plus zone names and item sets, which come from
   LibBabble and have no data file of their own
3. **Channels** — 7 checkboxes, each covering a group of `CHAT_MSG_*` events
   (Say also covers Yell; Party also covers instance chat; Whisper also covers
   Battle.net whispers)
4. **Language** — 14-language dropdown, plus the Test button
5. **Companion App** — OCR description and copyable download link.

## Slash Commands (Commands.lua)

| Command | Action |
|---------|--------|
| `/babel` | Show help (anything unrecognised does the same) |
| `/babel config` (or `settings`) | Open the settings panel |
| `/babel on` / `off` | Toggle the dictionary |
| `/babel test` | Mark a sample LFG line, forced even when the companion is running, and list each marked term with its meaning |
| `/babel log on/off` | Toggle WoW's chat file logging plus the periodic log flush |

Every reply goes through the locale table, so the commands report in the client's
language rather than in English.

## SavedVariables

`BabelChatDB` stores glossary preferences, chat-log settings and minimap state.
On upgrade, the addon migrates the old glossary preference and clears the
retired memory transport settings and serialized chat entries.

## Migration

On first load, and in this order: adopt `ChatTranslatorHelperDB` if that is all
the player has (the old addon name), rename the Spanish-derived setting keys
(`showMazz` → `showDungeons`, `showClases` → `showClasses`, and six more), and
only then fill in defaults. Any other order sees the new keys missing, defaults
them to `true`, and hands the player back every category they had switched off.
