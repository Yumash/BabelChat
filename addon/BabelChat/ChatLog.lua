-- Optional WoW chat log flushing for the companion's file fallback.
local _, addonTable = ...
local logFlushTicker

-- Chat log flush (toggle LoggingChat off/on to force WoW file buffer write)
function addonTable.StartLogFlush(interval)
    if logFlushTicker then return end
    interval = interval or 5
    logFlushTicker = C_Timer.NewTicker(interval, function()
        if LoggingChat() then
            LoggingChat(false)
            LoggingChat(true)
        end
    end)
end

function addonTable.StopLogFlush()
    if logFlushTicker then
        logFlushTicker:Cancel()
        logFlushTicker = nil
    end
end
