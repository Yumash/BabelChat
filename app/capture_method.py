"""The capture method this machine will use, named in the interface language.

`describe_backend` answers in English, and the settings page used to print that
answer as it came: "direct screen capture" under a Russian heading. The same
answer goes through the locale table here, so both front ends say it in whatever
language the rest of the page is in.
"""

from __future__ import annotations

from app.i18n import tr
from app.ocr_capture import describe_backend

#: describe_backend's wording, verbatim, and the key that names it on screen.
_METHOD_KEYS = {
    "direct screen capture": "ocr.method.direct",
    "grim (wlroots)": "ocr.method.grim",
    "Wayland screen sharing (asks once)": "ocr.method.portal",
}


def capture_method() -> str:
    """The capture method for the wizard and settings, in the interface language.

    Wording that is not in the table is shown as it came rather than as a key:
    a changed sentence in one language is a smaller defect than `ocr.method.x`
    on screen, and a test pins the table to describe_backend's own words.
    """
    described = describe_backend()
    key = _METHOD_KEYS.get(described)
    return tr(key) if key is not None else described
