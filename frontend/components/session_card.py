"""Řádek s jedním tréninkem (plán, historie)."""
import flet as ft
import config as C
from components.ui import ICONS


def session_card(s, on_click=None):
    done = s["status"] == "done"
    return ft.Container(
        padding=14, bgcolor=C.SURFACE, border_radius=18, on_click=on_click,
        content=ft.Row([
            ft.Text(s["day"], width=26, weight=ft.FontWeight.W_800,
                    color=C.MUTED if done else C.PRIMARY),
            ft.Container(ft.Icon(ICONS[s["kind"]], color=C.PRIMARY, size=22), width=44, height=44,
                         border_radius=14, bgcolor=C.PRIMARY_SOFT, alignment=ft.Alignment.CENTER),
            ft.Column([ft.Text(s["title"], size=15, weight=ft.FontWeight.W_700, color=C.INK),
                       ft.Text(s["meta"], size=12, color=C.MUTED)], spacing=2, expand=True),
            ft.Icon(ft.Icons.CHECK_CIRCLE if done else ft.Icons.CHEVRON_RIGHT,
                    color=C.PRIMARY if done else C.MUTED, size=22),
        ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
    )
