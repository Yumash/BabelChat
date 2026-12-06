-- DictEngine.lua — Dictionary gloss for chat
-- Based on WoW Translator by Pirson (CurseForge project 1431567)
--
-- What this is for. The dictionary holds ~430 gaming terms; it cannot translate
-- a sentence and should not pretend to. Its useful job is the part a sentence
-- translator gets WRONG — brez, gilded, soak, lf1m.
--
-- What it does to a chat line: nothing you can read. A term the dictionary
-- knows is tinted in the gloss colour and carries a link of our own; pointing
-- at it (or clicking it) shows what it means — see GlossTooltip.lua.
--
-- Writing the meaning into the line was tried twice, as a second line and then
-- as "ty = спасибо" appended to the message. Both were read as part of the
-- message: by the player, and by the screen-reading companion, which recognises
-- pixels — so the line keeps its text.

local ADDON_NAME, addonTable = ...

-- ==========================================
-- MASTER DICTIONARY & LOOKUP TABLES
-- ==========================================
-- An entry is { cell, english }: `cell` is the translation as the data file
-- writes it, alternatives included ("Героизм/БЛ"); `english` is the enUS cell,
-- which spells out an abbreviation and is shown under the translation.
local MasterDict = {}        -- single word (lower) → entry
local ByKey = {}             -- every indexed term (lower) → entry, for the tooltip
local PhraseIndex = {}       -- first word (lower) → { {lowerPhrase, entry}, ... }
-- LibBabble (zones / item sets) keyed the same way. The old build kept a flat
-- list of ~11,900 entries and ran string.find over every one of them for every
-- chat line, three times over when three chat frames showed the message. In a
-- busy Trade chat that is hundreds of thousands of scans a second.
local BabbleIndex = {}

local ipairs, pairs, type = ipairs, pairs, type
local string_gsub, string_lower = string.gsub, string.lower
local string_sub, string_len = string.sub, string.len
local string_byte, string_char = string.byte, string.char
local table_insert, table_sort, table_concat = table.insert, table.sort, table.concat

-- How many distinct terms one chat line may mark. Tinting a fourth word of a
-- sentence stops being a hint and starts being the message.
local MAX_TERMS = 3

-- The hyperlink written around a marked term: |Hbabel:<key>|h. Prefixing the
-- key is what tells our tooltip apart from an item, a player or a spell.
local LINK_PREFIX = "babel:"

-- LibBabble references (set on init)
local BZ, BI

function addonTable.InitLibBabble()
    BZ = LibStub("LibBabble-SubZone-3.0", true) and LibStub("LibBabble-SubZone-3.0"):GetUnstrictLookupTable()
    BI = LibStub("LibBabble-ItemSet-3.0", true) and LibStub("LibBabble-ItemSet-3.0"):GetUnstrictLookupTable()
end

-- ==========================================
-- HELPERS
-- ==========================================

local function FirstWord(phrase)
    return phrase:match("^[^%s]+") or phrase
end

-- Lua has no case folding beyond ASCII, so a sentence that opens with "Спс"
-- misses the key "спс" and the message the player wanted glossed comes back
-- untouched. For a Russian-speaking audience that is the first word of most
-- messages.
--
-- Cyrillic capitals are U+0410-U+042F, which UTF-8 writes as lead byte 208
-- followed by 144-175, with E as 208,129. Lower case is the same two bytes
-- wide, so folding by hand keeps every byte position in the message valid.
local CYR_LEAD_UPPER = string_char(208)
local CYR_LEAD_LOWER = string_char(209)
local CYR_UPPER = CYR_LEAD_UPPER .. "([" .. string_char(128) .. "-" .. string_char(175) .. "])"

local function Lower(text)
    return (string_gsub(string_lower(text), CYR_UPPER, function(trail)
        local code = string_byte(trail)
        if code == 129 then                      -- E -> e
            return CYR_LEAD_LOWER .. string_char(145)
        elseif code >= 144 and code <= 159 then  -- A-P, still under lead 208
            return CYR_LEAD_UPPER .. string_char(code + 32)
        elseif code >= 160 and code <= 175 then  -- R-YA, which crosses into 209
            return CYR_LEAD_LOWER .. string_char(code - 32)
        end
        return CYR_LEAD_UPPER .. trail
    end))
end

-- Multi-byte characters that are punctuation rather than letters, by lead byte.
-- 0xC2 opens U+0080-U+00BF: the non-breaking space, « », the section sign.
-- 0xE2 opens U+2000-U+2FFF: the em dash, curly quotes, the ellipsis, bullets.
-- Every other lead byte above 127 opens a letter as far as chat is concerned.
local NON_WORD_LEAD = { [194] = true, [226] = true }

-- The byte position where the character covering `pos` begins. Continuation
-- bytes are 0x80-0xBF, so walking back over them lands on the lead byte.
local function LeadByte(text, pos)
    local byte = string_byte(text, pos)
    while byte and byte >= 128 and byte < 192 and pos > 1 do
        pos = pos - 1
        byte = string_byte(text, pos)
    end
    return byte
end

-- Whether the character at `pos` is part of a word, and so whether a match may
-- begin or end beside it. Classifying by single byte treated every byte above
-- 127 as a letter, which made "«спс»" and "спс — 10g" unmatchable: the
-- guillemets and the em dash counted as part of the word.
local function IsWordCharAt(text, pos)
    if pos < 1 then return false end
    local lead = LeadByte(text, pos)
    if not lead then return false end
    if lead < 128 then
        return string_char(lead):match("[%w']") ~= nil
    end
    return not NON_WORD_LEAD[lead]
end

local function HasWordBoundaries(text, startPos, endPos)
    return not IsWordCharAt(text, startPos - 1) and not IsWordCharAt(text, endPos + 1)
end

-- ==========================================
-- BUILD MASTER DICTIONARY FROM DATA FILES
-- ==========================================
function addonTable.RebuildMasterDict()
    MasterDict = {}
    ByKey = {}
    PhraseIndex = {}
    BabbleIndex = {}

    local db = BabelChatDB
    if not db or not db.dict then return end

    local map = {
        { key = "showDungeons",   dict = addonTable.MazzRaidDict },
        { key = "showSocial",     dict = addonTable.SocialDict },
        { key = "showClasses",    dict = addonTable.ClasesDict },
        { key = "showCombat",     dict = addonTable.CombateDict },
        { key = "showTrade",      dict = addonTable.ComercioDict },
        { key = "showStats",      dict = addonTable.EstadisticasDict },
        { key = "showGroups",     dict = addonTable.GruposDict },
        { key = "showGuild",      dict = addonTable.HermandadDict },
        { key = "showProfessions", dict = addonTable.ProfesionesDict },
        { key = "showRoles",      dict = addonTable.RolesDict },
        { key = "showStatus",     dict = addonTable.EstadoDict },
        { key = "showSlang",      dict = addonTable.SlangDict },
        { key = "showEndgame",    dict = addonTable.EndgameDict },
    }

    local target = db.dict.targetLocale or "enUS"

    for _, entry in ipairs(map) do
        if entry.dict and db.dict.settings[entry.key] then
            for term, byLocale in pairs(entry.dict) do
                local lowerTerm = Lower(term)
                local meaning = { byLocale[target] or byLocale["enUS"] or term, byLocale["enUS"] or term }
                ByKey[lowerTerm] = meaning

                if lowerTerm:find(" ", 1, true) then
                    local head = FirstWord(lowerTerm)
                    PhraseIndex[head] = PhraseIndex[head] or {}
                    table_insert(PhraseIndex[head], { lowerTerm, meaning })
                else
                    MasterDict[lowerTerm] = meaning
                end
            end
        end
    end

    -- Longest phrase first, so "raid finder" wins over "raid" at the same spot.
    for _, bucket in pairs(PhraseIndex) do
        table_sort(bucket, function(a, b) return #a[1] > #b[1] end)
    end

    local babbleSources = {
        { data = BZ, active = db.dict.settings.showZones },
        { data = BI, active = db.dict.settings.showSets },
    }
    for _, source in ipairs(babbleSources) do
        if source.data and source.active then
            for english, localised in pairs(source.data) do
                -- Skip entries that translate to themselves: a partially
                -- localised table would otherwise emit "Elwynn = Elwynn".
                if #english > 3 and localised ~= english then
                    local lowerEnglish = Lower(english)
                    local head = FirstWord(lowerEnglish)
                    ByKey[lowerEnglish] = { localised, english }
                    BabbleIndex[head] = BabbleIndex[head] or {}
                    table_insert(BabbleIndex[head], { lowerEnglish, ByKey[lowerEnglish] })
                end
            end
        end
    end
    for _, bucket in pairs(BabbleIndex) do
        table_sort(bucket, function(a, b) return #a[1] > #b[1] end)
    end
end

-- ==========================================
-- HYPERLINK AND COLOUR RANGES
-- ==========================================
-- Item links and colour codes are structure, not words. A match inside one
-- would gloss part of an item name, and worse, could be reported at a position
-- that makes no sense to the reader.
local function FindProtectedRanges(text)
    local ranges = {}

    local searchStart = 1
    while true do
        local hStart = text:find("|H", searchStart, true)
        if not hStart then break end
        local firstH = text:find("|h", hStart + 2, true)
        if not firstH then break end
        local secondH = text:find("|h", firstH + 2, true)
        local hEnd = secondH and (secondH + 1) or (firstH + 1)
        table_insert(ranges, { hStart, hEnd })
        searchStart = hEnd + 1
    end

    -- Colour codes come in two shapes: |cffRRGGBB and the named |cnNAME:. The
    -- old code assumed the first and skipped a fixed ten characters looking for
    -- the closing |r, which walked straight past a short block's terminator and
    -- swallowed the rest of the line.
    searchStart = 1
    while true do
        local cStart = text:find("|c", searchStart, true)
        if not cStart then break end
        local rEnd = text:find("|r", cStart + 2, true)
        if not rEnd then break end
        table_insert(ranges, { cStart, rEnd + 1 })
        searchStart = rEnd + 2
    end

    table_sort(ranges, function(a, b) return a[1] < b[1] end)
    return ranges
end

-- Overlap, not containment: a term straddling the edge of a link is still
-- inside the link as far as the reader is concerned.
local function TouchesRange(ranges, startPos, endPos)
    for _, r in ipairs(ranges) do
        if startPos <= r[2] and endPos >= r[1] then return true end
    end
    return false
end

-- ==========================================
-- MATCH COLLECTION
-- ==========================================
-- Every occurrence of an indexed term, in message order: { pos, endPos, key,
-- term, entry }. `key` is the lower-cased dictionary key the tooltip looks up.
local function CollectMatches(text)
    local lower = Lower(text)
    local protected = FindProtectedRanges(text)
    local matches = {}
    local taken = {}

    local function claim(startPos, endPos, term, key, entry)
        if TouchesRange(protected, startPos, endPos) then return endPos end
        if TouchesRange(taken, startPos, endPos) then return endPos end
        if not HasWordBoundaries(text, startPos, endPos) then return endPos end
        table_insert(taken, { startPos, endPos })
        table_insert(matches, { pos = startPos, endPos = endPos, key = key, term = term, entry = entry })
        return endPos
    end

    -- Longest entry in a bucket that the message actually continues with.
    local function claimLongest(bucket, atPos)
        if not bucket then return end
        for _, entry in ipairs(bucket) do
            local endPos = atPos + #entry[1] - 1
            if string_sub(lower, atPos, endPos) == entry[1] then
                claim(atPos, endPos, string_sub(text, atPos, endPos), entry[1], entry[2])
                return
            end
        end
    end

    -- One pass over the message, a word at a time. A "word" is a maximal run of
    -- word characters, which is what makes "dps/heal", "gg,wp" and "brb/afk"
    -- work: splitting on whitespace and then trimming the ends only ever saw
    -- those as one token, so they went to the dictionary as one key and missed.
    -- That is the canonical shape of an LFG line, and it used to gloss.
    --
    -- Scanning by character class also means a non-breaking space or an em dash
    -- separates words for free — its lead byte is punctuation — so there is no
    -- rewriting of the message beforehand and no byte offsets to keep in step.
    local length = string_len(text)
    local pos = 1
    while pos <= length do
        if not IsWordCharAt(text, pos) then
            pos = pos + 1
        else
            local wordStart = pos
            while pos <= length and IsWordCharAt(text, pos) do
                pos = pos + 1
            end
            local wordEnd = pos - 1

            local bare = string_sub(text, wordStart, wordEnd)
            local bareLower = Lower(bare)

            -- Phrases are consulted from the word's own position, so punctuation
            -- in front of one cannot downgrade it to its first word — "«raid
            -- finder»" used to gloss "raid", a shorter answer and the wrong one.
            claimLongest(PhraseIndex[bareLower], wordStart)
            claimLongest(BabbleIndex[bareLower], wordStart)

            local single = MasterDict[bareLower]
            if single then
                claim(wordStart, wordEnd, bare, bareLower, single)
            end
        end
    end

    table_sort(matches, function(a, b) return a.pos < b.pos end)
    return matches
end

-- The occurrences a chat line will mark: the first MAX_TERMS distinct terms of
-- the message, every time each of them appears. A term that only shows up
-- after three others is left alone — there is nothing special about it that a
-- reader would miss, and the fourth tint is where a hint turns into noise.
local function Markable(text)
    local matches = CollectMatches(text)
    local kept, seen = {}, {}
    local distinct = 0
    for _, match in ipairs(matches) do
        if seen[match.key] then
            table_insert(kept, match)
        elseif distinct < MAX_TERMS then
            seen[match.key] = true
            distinct = distinct + 1
            table_insert(kept, match)
        end
    end
    return distinct > 0 and kept or nil
end

-- ==========================================
-- COLOUR CONTEXT
-- ==========================================

-- For each marked occurrence, the colour codes that were open around it. A
-- mark ends in |r, which closes the tint; without putting the enclosing codes
-- back, everything after the first marked word in a coloured message — a yell,
-- a channel name, a class-coloured line — drops to the default colour.
--
-- |r restores the colour that was open before the last |c, so the open codes
-- are a stack. It is read straight off the message, once, in step with the
-- occurrences; codes inside a hyperlink are read like any other, which is
-- right: they balance.
local function OpenColours(text, occurrences)
    local open = {}
    local colours = {}
    local at = 1
    for index, occurrence in ipairs(occurrences) do
        local limit = occurrence.pos
        while at < limit do
            local code = text:find("|", at, true)
            if not code or code >= limit then break end
            if text:sub(code, code + 2) == "|cn" then
                -- "|cnNAME:" ends at its colon, not at the next control character
                local finish = text:find(":", code + 3, true)
                if finish then
                    table_insert(open, text:sub(code, finish))
                    at = finish + 1
                else
                    at = code + 3
                end
            elseif text:sub(code, code + 1) == "|c" then
                table_insert(open, text:sub(code, code + 9))
                at = code + 10
            elseif text:sub(code, code + 1) == "|r" then
                open[#open] = nil
                at = code + 2
            else
                at = code + 1
            end
        end
        colours[index] = table_concat(open)
    end
    return colours
end

-- ==========================================
-- PUBLIC API
-- ==========================================

-- How many entries the engine currently holds, across all three of the places
-- it keeps them. Exported so a test can watch a category toggle take effect
-- rather than infer it from the shape of the source.
function addonTable.MasterDictSize()
    local count = 0
    for _ in pairs(MasterDict) do count = count + 1 end
    for _, bucket in pairs(PhraseIndex) do count = count + #bucket end
    for _, bucket in pairs(BabbleIndex) do count = count + #bucket end
    return count
end

function addonTable.ShouldSuppressGloss()
    local db = BabelChatDB
    if not db or not db.dict then return false end
    -- Two states, because "never" is what `dict.enabled = false` already means.
    if db.dict.mode == "always" then return false end
    return (db.companion and db.companion.enabled) == true
end

function addonTable.GlossAllowed(force)
    local db = BabelChatDB
    if type(db) ~= "table" or not db.dict or not db.dict.enabled then return false end
    return force or not addonTable.ShouldSuppressGloss()
end

-- The terms a line would mark, once each and in message order:
-- { term, key, cell, english }. Returns nil when the line is not marked.
function addonTable.GlossEntries(text, force)
    if type(text) ~= "string" or not addonTable.GlossAllowed(force) then return nil end

    local kept = Markable(text)
    if not kept then return nil end

    local entries, seen = {}, {}
    for _, match in ipairs(kept) do
        if not seen[match.key] then
            seen[match.key] = true
            table_insert(entries, { term = match.term, key = match.key, cell = match.entry[1], english = match.entry[2] })
        end
    end
    return entries
end

-- What a link of ours means: { term, key, cell, english } for a dictionary
-- key, or nil when the dictionary no longer has it — a category switched off
-- after the line was written, or a key that was never ours. `english` is left
-- out when it only repeats the term or the translation: spelling out "warlock"
-- as "Warlock" is not an explanation.
function addonTable.LookupTerm(key)
    local lower = Lower(key)
    local entry = ByKey[lower]
    if not entry then return nil end
    local english = entry[2]
    if Lower(english) == lower or english == entry[1] then english = nil end
    return { term = key, key = lower, cell = entry[1], english = english }
end

-- Returns (displayText, changed). `changed` is what the chat filter uses to
-- decide whether to rewrite the line.
-- `force` skips the "stay quiet while the companion is running" rule. Only
-- /babel test passes it: a test that answers "no dictionary match" because the
-- addon is deliberately silent is telling the player the wrong thing, and the
-- one moment they are looking for an answer is the worst moment to be coy.
--
-- The words of the message are not touched. Each marked term is wrapped in the
-- gloss colour and a link of our own, so the line still reads — and is still
-- read off the screen by the companion — as what the player typed.
function addonTable.TranslateChat(text, force)
    if type(text) ~= "string" or not addonTable.GlossAllowed(force) then
        return text, false
    end

    local kept = Markable(text)
    if not kept then
        return text, false
    end

    local tint = "|cff" .. (BabelChatDB.dict.chatColor or "808080")
    local colours = OpenColours(text, kept)

    local out = {}
    local from = 1
    for index, match in ipairs(kept) do
        table_insert(out, string_sub(text, from, match.pos - 1))
        table_insert(out, tint .. "|H" .. LINK_PREFIX .. match.key .. "|h")
        table_insert(out, string_sub(text, match.pos, match.endPos))
        table_insert(out, "|h|r" .. colours[index])
        from = match.endPos + 1
    end
    table_insert(out, string_sub(text, from))

    return table_concat(out), true
end

-- Exposed for tests: the pieces above are where the defects lived.
addonTable._CollectMatches = CollectMatches
addonTable._FindProtectedRanges = FindProtectedRanges
addonTable.GlossLinkPrefix = LINK_PREFIX

