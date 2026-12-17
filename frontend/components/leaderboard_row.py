"""Řádek žebříčku."""
import flet as ft
import config as C
from components.ui import fmt_num

POS_COLORS = {"1": C.GOLD, "2": C.SILVER, "3": C.BRONZE}


def leaderboard_row(pos, name, initials, points, me=False, unit="b."):
    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=12, vertical=10), border_radius=14,
        bgcolor=C.PRIMARY_SOFT if me else None,
        content=ft.Row([
            ft.Text(pos, width=18, size=15, weight=ft.FontWeight.W_800,
                    color=C.PRIMARY if me else POS_COLORS.get(pos, C.MUTED)),
            ft.CircleAvatar(content=ft.Text(initials, size=12, weight=ft.FontWeight.W_700, color=C.INK),
                            bgcolor=C.BG, radius=18),
            ft.Text(name, expand=True, size=15, color=C.INK,
                    weight=ft.FontWeight.W_700 if me else ft.FontWeight.W_500),
            ft.Text(f"{fmt_num(points)} {unit}", size=14, weight=ft.FontWeight.W_700, color=C.INK),
        ], spacing=12),
    )