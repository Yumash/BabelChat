-- GlossTooltip.lua — what a marked term means
--
-- DictEngine tints each term it knows and wraps it in a link of our own
-- (|Hbabel:<key>|h). This file answers that link: pointing at the term shows
-- its meaning, and so does clicking it. The chat line itself stays as typed.
--
-- Two ways in, because the clients differ. Hooking the FrameXML handlers covers
-- every chat window at once and is what a current client has. Where those
-- handlers do not exist, the same two scripts are hooked on each chat frame
-- instead, and when a client has neither, the click still works: the click
-- handler is as old as hyperlinks in chat.

local ADDON_NAME, addonTable = ...

local strsub = string.sub

local installed = false
local showing = false

-- Whether `link` is ours and the dictionary still has it. Returns the entry.
local function MeaningOf(link)
    if type(link) ~= "string" then return nil end
    local prefix = addonTable.GlossLinkPrefix
    if strsub(link, 1, #prefix) ~= prefix then return nil end
    return addonTable.LookupTerm(strsub(link, #prefix + 1))
end

-- Shows the meaning of `link`. `anchor` is "frame" (beside the chat window the
-- cursor is in) or "cursor" (after a click); `term` is the text as displayed,
-- when the client passes it. Returns false — and touches no tooltip — for any
-- link that is not ours, so an item, a player or a spell keeps its own.
function addonTable.ShowGlossTooltip(owner, link, anchor, term)
    local entry = MeaningOf(link)
    if not entry then return false end

    local tooltip = GameTooltip
    if anchor == "cursor" then
        tooltip:SetOwner(UIParent, "ANCHOR_CURSOR")
    else
        GameTooltip_SetDefaultAnchor(tooltip, owner)
    end
    tooltip:ClearLines()
    tooltip:AddLine((term or entry.key) .. " = " .. entry.cell)
    -- The English spells the term out: "lfm — Looking for more". The engine
    -- leaves it out when it would only repeat the term.
    if entry.english then
        tooltip:AddLine(entry.english, 0.62, 0.62, 0.62)
    end
    tooltip:Show()
    showing = true
    return true
end

-- Hides the tooltip, but only the one this addon showed. An item tooltip under
-- the cursor belongs to the game, and closing it here would blink it away.
function addonTable.HideGlossTooltip()
    if not showing then return false end
    showing = false
    GameTooltip:Hide()
    return true
end

local function HookEachChatFrame()
    for index = 1, NUM_CHAT_WINDOWS or 0 do
        local frame = _G["ChatFrame" .. index]
        if frame then
            -- pcall: a client whose chat frames do not know a script type
            -- raises on HookScript, and losing hover is not losing the addon.
            pcall(frame.HookScript, frame, "OnHyperlinkEnter", function(self, link, text)
                addonTable.ShowGlossTooltip(self, link, "frame", text)
            end)
            pcall(frame.HookScript, frame, "OnHyperlinkLeave", function()
                addonTable.HideGlossTooltip()
            end)
        end
    end
end

-- Called once, after the dictionary is built.
function addonTable.InstallGlossTooltip()
    if installed then return end
    if not hooksecurefunc then return end
    installed = true

    if ChatFrame_OnHyperlinkShow then
        hooksecurefunc("ChatFrame_OnHyperlinkShow", function(frame, link)
            addonTable.ShowGlossTooltip(frame, link, "cursor")
        end)
    end
    if ChatFrame_OnHyperlinkEnter and ChatFrame_OnHyperlinkLeave then
        hooksecurefunc("ChatFrame_OnHyperlinkEnter", function(frame, link, text)
            addonTable.ShowGlossTooltip(frame, link, "frame", text)
        end)
        hooksecurefunc("ChatFrame_OnHyperlinkLeave", function()
            addonTable.HideGlossTooltip()
        end)
    else
        HookEachChatFrame()
    end
end
