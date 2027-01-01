"""Kamarádi, žebříček a challenge."""
import flet as ft
import api
import config as C
from components.ui import page_title, section_title, card, challenge_card
from components.leaderboard_row import leaderboard_row


def build(state, go):
    mine = [c for c in api.get_challenges() if c["joined"]]
    search_bar = card(
        ft.Row(
            [
                ft.Icon(ft.Icons.SEARCH_ROUNDED, size=20, color=C.MUTED),
                ft.Text("Hledat profily…", size=14, color=C.MUTED, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT_ROUNDED, size=20, color=C.MUTED),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.symmetric(horizontal=14, vertical=12),
        on_click=lambda e: go("people"),
    )
    return ft.Column([
        page_title("Komunita", "Žebříček a challenge"),
        search_bar,
        section_title("Žebříček týdne", "Podle cviku", lambda e: go("leaderboard")),
        card(ft.Column([
            leaderboard_row(
                *r,
                on_click=(lambda e: go(4)) if r[4] else (lambda e, i=r[2]: go("user", initials=i, back=3)),
            ) for r in api.get_leaderboard()
        ], spacing=2), padding=8),
        section_title("Challenge", "Zobrazit vše", lambda e: go("challenges")),
        *[challenge_card(c, width=None, on_click=lambda e, i=c["id"]: go("challenges", challenge_id=i))
          for c in mine],
        ft.Container(height=16),
    ], spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)