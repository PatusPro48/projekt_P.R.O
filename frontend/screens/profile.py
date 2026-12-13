import flet as ft
import config as C
from components.ui import page_title, card

def build(page):
    return ft.Text("Přehled")

def _stat(value, label):
    return card(ft.Column([ft.Text(str(value), size=22, weight=ft.FontWeight.W_800, color=C.INK),
                           ft.Text(label, size=12, color=C.MUTED)],
                          horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
                padding=14)


def build(state, go):
    u = state.user
    return ft.Column([
        page_title("Profil"),
        ft.Column([
            ft.CircleAvatar(content=ft.Text(u["initials"], size=26, weight=ft.FontWeight.W_800, color=C.PRIMARY),
                            bgcolor=C.PRIMARY_SOFT, radius=44),
            ft.Text(u["name"], size=22, weight=ft.FontWeight.W_800, color=C.INK),
            ft.Text(u["email"], size=13, color=C.MUTED),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
        ft.Row([ft.Container(_stat(u["streak"], "dní v řadě"), expand=True),
                ft.Container(_stat(u["workouts"], "tréninků"), expand=True),
                ft.Container(_stat(u["points"], "bodů"), expand=True)], spacing=10),
        ft.OutlinedButton("Odhlásit se", icon=ft.Icons.LOGOUT, height=48,
                          on_click=lambda e: state.logout(),
                          style=ft.ButtonStyle(color=C.STREAK, shape=ft.RoundedRectangleBorder(radius=14))),
    ], spacing=18, scroll=ft.ScrollMode.AUTO, expand=True)
