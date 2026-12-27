# OCR replay for 3.5.0-alpha.6

The alpha.6 source archive includes the corrected runner. Only for the alpha.5 source archive, replace `tools/replay_chat.py` with [the corrected runner](https://github.com/Yumash/BabelChat/releases/download/v3.5.0-alpha.5/replay_chat.py). The archived runner fails at shutdown. The desktop packages do not use this tool.

From the repository root, install the project requirements and provision models with `python tools/fetch_ocr_models.py`. Use `python tools/replay_chat.py` for two font sizes on both Latin and East Slavic profiles. On Linux supply `--font /path/to/font.ttf` with Cyrillic coverage. The model loader may download missing files. The harness replaces the translation client with a local recorder, ignores the first frame as history and prints counts instead of chat text.

To test a real anonymised sequence, run `python tools/replay_chat.py manifest.json`. Store the manifest next to cropped PNGs, outside the repository. Each frame lists only newly delivered message bodies, in order. Use deliberately injected non-sensitive markers for content that must stay out of provider requests.

```json
{"script":"eslav","forbidden":["notification marker"],"frames":[
  {"image":"001.png","new":[]},
  {"image":"002.png","new":["pull boss 1"]},
  {"image":"003.png","new":["pull boss 2"]},
  {"image":"004.png","new":[]}
]}
```

A frame mismatch or forbidden request returns a non-zero exit status. The measured P95 covers local processing after a frame is available, including initialisation on the first relevant line. It excludes polling, rendering and real translation latency. The synthetic run is a regression check only. Retail and Forever acceptance still needs real sequences with multiple scales, backgrounds, scrolling speeds, repeated numbers, private channels and overlapping notifications. The targets are ≥99% delivery, ≤0.5% duplicates, zero private markers and missed command numbers, and P95 ≤1.5 s to the visible original in game.
