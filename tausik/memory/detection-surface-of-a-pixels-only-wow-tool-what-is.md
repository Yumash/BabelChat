---
slug: detection-surface-of-a-pixels-only-wow-tool-what-is
title: "Detection surface of a pixels-only WoW tool: what is documented, inferred and unknown"
type: context
tags:
  - eula
  - forever
  - ocr
  - research
  - screen-capture
  - warden
task: null
edges: []
---

Research result (web, checked 2026-12-06) behind the choice of a screen-only transport for Forever.

DOCUMENTED BY BLIZZARD — Anti-Cheating Agreement, page dated 2016-02-03 (https://www.blizzard.com/legal/cd5930c0-2784-420c-a23d-1e0d6ff8599b/anti-cheating-vereinbarung), four "limited scans": the game's RAM; the game process for attached code; the Windows Process List for "confirmed hacking, botting or cheating programs"; the Windows Handles list for processes holding a handle to the game process, with further reads limited to those processes. EULA 1.C.6 (https://www.blizzard.com/en-us/legal/fba4d00f-c7e4-4883-b8b9-1b4500a402ea/blizzard-end-user-license-agreement) bans any unauthorized process that "intercepts, collects, reads, or 'mines' information generated or stored by the Platform". Both texts are SILENT on screen capture, rendered pixels, OCR, overlays and translation; silence is not permission.

CAPTURE FOOTPRINT — mss calls GetWindowDC/CreateCompatibleDC/BitBlt and dxcam calls IDXGIOutput1::DuplicateOutput; neither calls OpenProcess, so the handles-list scan has nothing to match from the capture path. No documented Microsoft API tells a window it is captured by BitBlt or Desktop Duplication. A window can blank itself in captures with SetWindowDisplayAffinity(WDA_MONITOR / WDA_EXCLUDEFROMCAPTURE, 2004+).

INFERRED OR WEAK — window-title scanning is community consensus, never named by Blizzard; fishing-bot READMEs advise renaming title and process and cite no evidence. Scan logic is server-delivered and changes without a patch.

PRECEDENT — a pixels-only fishing bot (Eggobot) was marked "[DETECTED ON LIVE]" in 2019, cause unstated (https://www.ownedcore.com/forums/world-of-warcraft/world-of-warcraft-bots-programs/734692-eggobot-v2-pixel-based-bfa-fishing-bot-detected-live.html). A blind player reports screen readers "SKU" and "WoW Vision" not working on WoW Forever (forum, 2026-09-19, player claim).

OPEN — whether WoW sets display affinity; any kernel driver for Retail/Forever (none evidenced; Ricochet is Call of Duty only); what Windows Graphics Capture and the Wayland portal expose to the captured game; Blizzard's stance on OCR and overlays.

How to apply: memory vs screen differs in DETECTION SURFACE (the handles list), not in permission. Never claim OCR mode is safe or allowed (convention "docs do not promise what only Blizzard knows"); do not add renaming or concealment features — unproven, and they make the tool look like a cheat to a human reviewer.
