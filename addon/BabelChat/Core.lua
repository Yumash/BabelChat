-- BabelChat addon initialization and chat glossary.

local ADDON_NAME, addonTable = ...
local L = addonTable.L

local PREFIX = "|cffffff00[|r|cffd597ffBabelChat|r|cffffff00]|r "

local function Print(msg)
    print(PREFIX .. msg)
end

-- ==========================================
-- DEFAULT DATABASE
-- ==========================================
local DEFAULTS = {
    -- Dictionary settings (from Pirson's WoWTranslator)
    dict = {
        enabled = true,
        -- Filled in from the client locale on first run; see
        -- AutoDetectLocale. Left unset here on purpose: a shipped
        -- default is a language chosen for somebody else.
        targetLocale = false,
        -- Grey marks the words that have a dictionary tooltip.
        chatColor = "808080",
        settings = {
            showDungeons = true,
            showSocial = true,
            showClasses = true,
            showCombat = true,
            showTrade = true,
            showStats = true,
            showGroups = true,
            showGuild = true,
            showProfessions = true,
            showRoles = true,
            showStatus = true,
            showSlang = true,
            showEndgame = true,
            showZones = true,
            showSets = true,
            skipSameLanguage = true,
            channels = {}
        }
    },
    -- Optional WoW chat logging for the companion's file fallback.
    companion = {
        autoLog = false,
        flushInterval = 5,
    },
    -- First run flag
    firstRun = true,
    -- Minimap icon
    minimap = {},
}

-- ==========================================
-- SETTING KEY MIGRATION
-- ==========================================
-- The category toggles were named after the Spanish source this dictionary came
-- from — showMazz (mazmorras), showClases, showComercio — which meant nobody
-- reading their own SavedVariables could tell what they controlled.
--
-- Renaming them without moving the values would silently re-enable every
-- category a player had switched off: the old key stops being read, the new one
-- is absent, and ApplyDefaults fills it with `true`.
addonTable.SETTING_RENAMES = {
    showMazz        = "showDungeons",
    showClases      = "showClasses",
    showCombate     = "showCombat",
    showComercio    = "showTrade",
    showGrupos      = "showGroups",
    showHermandad   = "showGuild",
    showEstado      = "showStatus",
    showProfesiones = "showProfessions",
}

-- Returns how many values it moved, which makes the migration testable and
-- makes "it ran and found nothing" distinguishable from "it did not run".
function addonTable.MigrateSettingKeys(settings)
    if type(settings) ~= "table" then return 0 end
    local moved = 0
    for old, new in pairs(addonTable.SETTING_RENAMES) do
        if settings[old] ~= nil then
            -- A value already under the new name wins: it is what the player
            -- last chose in a version that used it. Running this twice is
            -- therefore a no-op, which matters because it runs on every load.
            if settings[new] == nil then
                settings[new] = settings[old]
                moved = moved + 1
            end
            settings[old] = nil
        end
    end
    return moved
end

-- Deep merge defaults into db (non-destructive)
local function ApplyDefaults(db, defaults)
    for k, v in pairs(defaults) do
        if type(v) == "table" then
            if db[k] == nil then db[k] = {} end
            if type(db[k]) == "table" then
                ApplyDefaults(db[k], v)
            end
        elseif db[k] == nil then
            db[k] = v
        end
    end
end

-- Which language the gloss is written in. Taken from the client on first run.
--
-- This used to compare against "enUS" while the shipped default was "esES" — a
-- leftover from the Spanish addon this dictionary came from — so the check
-- never fired and a Russian player's gloss came out in Spanish. Nobody would
-- report that as a bug in locale detection; they would report that the
-- dictionary is wrong.
local function AutoDetectLocale()
    local db = BabelChatDB
    local clientLocale = GetLocale()
    -- enGB clients read the enUS tables; nothing ships a separate enGB column.
    if clientLocale == "enGB" then clientLocale = "enUS" end

    -- Anyone who saved a config before this shipped carries "esES", because
    -- that was the default. On a Spanish client that is a real choice and is
    -- left alone; anywhere else it is the old default, and it is the reason
    -- their gloss has been coming out in a language they do not read.
    if not db.dict.localeMigrated and db.dict.targetLocale == "esES" and clientLocale ~= "esES" and clientLocale ~= "esMX" then
        db.dict.targetLocale = nil
    end

    db.dict.localeMigrated = true
    if db.dict.targetLocale then return end
    db.dict.targetLocale = clientLocale or "enUS"
end

-- ==========================================
-- CHAT GLOSSARY FILTER
-- ==========================================
local CHAT_EVENTS = {
    "CHAT_MSG_SAY", "CHAT_MSG_YELL",
    "CHAT_MSG_WHISPER", "CHAT_MSG_WHISPER_INFORM",
    "CHAT_MSG_BN_WHISPER",
    "CHAT_MSG_PARTY", "CHAT_MSG_PARTY_LEADER",
    "CHAT_MSG_RAID", "CHAT_MSG_RAID_LEADER", "CHAT_MSG_RAID_WARNING",
    "CHAT_MSG_INSTANCE_CHAT", "CHAT_MSG_INSTANCE_CHAT_LEADER",
    "CHAT_MSG_GUILD", "CHAT_MSG_OFFICER",
    "CHAT_MSG_CHANNEL", "CHAT_MSG_EMOTE",
    "CHAT_MSG_BATTLEGROUND", "CHAT_MSG_BATTLEGROUND_LEADER",
}

local function ChatFilter(self, event, text, author, ...)
    local db = BabelChatDB
    if not db then return end

    -- Dictionary translation (if enabled and channel not filtered)
    local translated, wasChanged
    local dictChannelEnabled = not db.dict.settings.channels or db.dict.settings.channels[event] ~= false
    if db.dict.enabled and dictChannelEnabled then
        -- pcall for safety (secret values in instance chat)
        local ok, t, c = pcall(addonTable.TranslateChat, text)
        if ok then
            translated, wasChanged = t, c
        end
    end

    -- Return modified text for inline chat display
    if wasChanged then
        return false, translated, author, ...
    end
end

-- ==========================================
-- INITIALIZATION
-- ==========================================
local initFrame = CreateFrame("Frame")
initFrame:RegisterEvent("PLAYER_LOGIN")

-- Everything that has to happen to BabelChatDB before anything reads it, in
-- the one order that is correct: adopt the old addon's table if that is all
-- the player has, rename the Spanish-derived keys, and only then fill in
-- defaults. The other order sees the new keys missing, defaults them to
-- `true`, and hands every player back the categories they had switched off.
--
-- Exported rather than left inline in the event handler so it can run without
-- a game underneath it: that ordering is the part most worth a test, and it
-- was unreachable while it lived inside OnEvent.
function addonTable.InitialiseSavedVariables()
    -- Migrate from old ChatTranslatorHelper if present
    if ChatTranslatorHelperDB and not BabelChatDB then
        BabelChatDB = ChatTranslatorHelperDB
        Print("|cFF40FF40Migrated settings from ChatTranslatorHelper.|r")
    end

    -- Initialize database
    if not BabelChatDB then
        BabelChatDB = {}
    end
    -- Rename the Spanish-derived setting keys BEFORE defaults are filled in.
    -- The other order would see the new keys missing, default them to `true`,
    -- and hand every player back the categories they had switched off.
    if BabelChatDB.dict and BabelChatDB.dict.settings then
        addonTable.MigrateSettingKeys(BabelChatDB.dict.settings)
    end
    ApplyDefaults(BabelChatDB, DEFAULTS)

    local db = BabelChatDB
    -- Preserve the effective old preference once. The saved buffer flag
    -- does not indicate whether the screen-reading app is running.
    if db.dict.mode ~= "manual" then
        if db.dict.mode ~= "always" and db.companion.enabled == true then
            db.dict.enabled = false
        end
        db.dict.mode = "manual"
    end
    -- Clear retired transport settings and serialized chat from previous installs.
    db.companion.enabled = nil
    db.companion.verbose = nil
    db.companion.pollFallback = nil
    db.wctbuf = nil
    db.wctAnchor = nil
    db.wctSeq = nil
    db.wctFlush = nil

    -- Initialize default channel states
    for _, e in ipairs(CHAT_EVENTS) do
        if db.dict.settings.channels[e] == nil then
            db.dict.settings.channels[e] = true
        end
    end

    AutoDetectLocale()
    return db
end

addonTable.ChatFilter = ChatFilter

initFrame:SetScript("OnEvent", function(self, event)
    local db = addonTable.InitialiseSavedVariables()

    -- Initialize LibBabble
    addonTable.InitLibBabble()

    -- Build master dictionary
    addonTable.RebuildMasterDict()

    -- Register chat event filter for all channels
    for _, e in ipairs(CHAT_EVENTS) do
        ChatFrame_AddMessageEventFilter(e, ChatFilter)
    end

    -- The filter marks known terms with a link of ours; this answers the link
    addonTable.InstallGlossTooltip()

    -- Start chat log flush if auto-logging enabled
    if db.companion.autoLog then
        if not LoggingChat() then LoggingChat(true) end
        addonTable.StartLogFlush(db.companion.flushInterval)
    end

    -- Create config UI
    addonTable.CreateConfigUI()

    -- Minimap button
    local LDB = LibStub("LibDataBroker-1.1", true)
    local LDBIcon = LibStub("LibDBIcon-1.0", true)
    if LDB and LDBIcon then
        local dataObject = LDB:NewDataObject("BabelChat", {
            type = "launcher",
            icon = "Interface\\AddOns\\BabelChat\\img\\icon",
            OnClick = function()
                if Settings and Settings.OpenToCategory and addonTable.categoryID then
                    Settings.OpenToCategory(addonTable.categoryID)
                end
            end,
            OnTooltipShow = function(tooltip)
                tooltip:AddLine(L["QT_MINIMAP_TT"] or "Click: Open Settings")
            end,
        })
        if not LDBIcon:IsRegistered("BabelChat") then
            LDBIcon:Register("BabelChat", dataObject, db.minimap)
        end
    end

    -- First run: show welcome popup
    if db.firstRun then
        db.firstRun = false
        C_Timer.After(3, function()
            addonTable.ShowWelcomeFrame()
        end)
    else
        Print(L["CHAT_LOADED"])
    end
end)
