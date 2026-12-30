"""Nastavení aplikace a barevné tokeny."""
USE_MOCKS = True                    # True = data z mocks.py, False = reálné API
API_URL = "http://localhost:8000/"   # adresa backendu (až bude)

LIGHT_THEME = {
    "BG": "#F3F5F9",
    "SURFACE": "#FFFFFF",
    "INK": "#162038",
    "MUTED": "#6B7690",
    "PRIMARY": "#3B3FE8",
    "PRIMARY_SOFT": "#E4E5FC",
}

DARK_THEME = {
    "BG": "#0F1420",
    "SURFACE": "#1A2233",
    "INK": "#EEF1F7",
    "MUTED": "#94A0B8",
    "PRIMARY": "#5C60F5",
    "PRIMARY_SOFT": "#262B54",
}

DARK = False

BG = LIGHT_THEME["BG"]
SURFACE = LIGHT_THEME["SURFACE"]
INK = LIGHT_THEME["INK"]
MUTED = LIGHT_THEME["MUTED"]
PRIMARY = LIGHT_THEME["PRIMARY"]
PRIMARY_SOFT = LIGHT_THEME["PRIMARY_SOFT"]
STREAK = "#FF6B4A"
TEAL = "#17A88A"
GOLD = "#F2B632"
SILVER = "#9AA3B8"
BRONZE = "#C98A5B"


def set_dark_mode(enabled: bool) -> None:
    global DARK, BG, SURFACE, INK, MUTED, PRIMARY, PRIMARY_SOFT
    DARK = enabled
    palette = DARK_THEME if enabled else LIGHT_THEME
    BG = palette["BG"]
    SURFACE = palette["SURFACE"]
    INK = palette["INK"]
    MUTED = palette["MUTED"]
    PRIMARY = palette["PRIMARY"]
    PRIMARY_SOFT = palette["PRIMARY_SOFT"]