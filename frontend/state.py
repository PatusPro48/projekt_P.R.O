token = None

def is_logged_in() -> bool:
    return token is not None

def logout():
    global token
    token = None

"""Sdílený stav aplikace (přihlášený uživatel, aktivní záložka)."""
from dataclasses import dataclass
from typing import Callable, Optional


@dataclass
class AppState:
    user: Optional[dict] = None
    tab: int = 0
    logout: Optional[Callable] = None        # nastaví main.py
    toggle_theme: Optional[Callable] = None  # nastaví main.py