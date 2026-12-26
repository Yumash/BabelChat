"""Reject a desktop crop outside the foreground game on Windows."""

import ctypes
from ctypes import wintypes


def game_window(box):
    user = ctypes.windll.user32
    user.GetForegroundWindow.restype = wintypes.HWND
    hwnd = user.GetForegroundWindow()
    if not hwnd:
        return None
    name = ctypes.create_unicode_buffer(256)
    user.GetClassNameW(wintypes.HWND(hwnd), name, len(name))
    if not name.value.startswith("GxWindowClass"):
        return None
    user.GetWindowTextW(wintypes.HWND(hwnd), name, len(name))
    if not name.value.casefold().startswith("world of warcraft"):
        return None
    user.WindowFromPoint.restype = wintypes.HWND
    for x in (0, box["width"] // 2, box["width"] - 1):
        for y in (0, box["height"] // 2, box["height"] - 1):
            point = wintypes.POINT(box["left"] + x, box["top"] + y)
            if user.WindowFromPoint(point) != hwnd:
                return None
    return hwnd
