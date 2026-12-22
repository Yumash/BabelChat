# BabelChat

Chat in a language you don't read, translated where you're already looking.

## On its own

Install it and play. Nothing to configure, no account, no key.

Known gaming terms are highlighted in the line, and the meaning is on the
tooltip when you point at one (or click it):

```
wtb gilded crest, cod
```

`wtb`, `gilded` and `crest` are tinted; the tooltip over `wtb` reads "wtb = Buy".
The line keeps its own words — nothing is written after it.

**438 terms in 14 languages**, plus every zone and item-set name from LibBabble.
The language comes from your WoW client, so a Russian client glosses in Russian.

## With the companion app

The [companion app](https://github.com/Yumash/BabelChat/releases) reads a selected
chat area and translates whole messages in a desktop overlay. The download link
is also in `/babel config`. Use `/babel off` while using the overlay and
`/babel on` to return to the in-game glossary.

## Commands

| Command | What it does |
|---|---|
| `/babel` | help |
| `/babel config` | settings panel |
| `/babel on` / `off` | glossary on or off |
| `/babel test [text]` | try the glossary on a sample or your own text |
| `/babel companion` | companion buffer status |

## Credits

The glossary began as [WoW Translator](https://www.curseforge.com/wow/addons/wow-translator)
by **Pirson** (MIT), which contributed 314 terms across 14 languages. BabelChat
added slang and a current Endgame/Midnight set, rewrote the matching engine, and
built the companion app.

- **Pirson** — glossary data and the in-game translation idea — [Buy Me a Coffee](https://buymeacoffee.com/franciscorb)
- **Andrey Yumashev** — addon, companion app, translation engine
- **AhegaoZKun** — Linux/Wayland support, Microsoft Translator backend

MIT License. Full description, provider comparison and privacy notes:
<https://github.com/Yumash/BabelChat>


## WoW: Forever

For WoW: Forever (Camelot), use the `BabelChat_Camelot.toc` manifest in the
addon folder. It targets interface `16001` and loads the same addon code and
libraries as the Retail manifest. Install the `BabelChat` folder in Forever's
`Interface/AddOns` directory.
