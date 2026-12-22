import flet as ft
import api
import config as C
from components.ui import page_title, card
from components.session_card import session_card

def build(page):
    return ft.Text("Přehled")

def build(state, go):
    sessions = api.get_sessions()
    done = sum(1 for s in sessions if s["status"] == "done")
    return ft.Column([
        page_title("Plán", "Tento týden"),
        card(ft.Row([
            ft.Column([ft.Text(f"{done} z {len(sessions)}", size=26, weight=ft.FontWeight.W_800, color="#FFFFFF"),
                       ft.Text("tréninků hotovo", size=13, color="#C9CAFB")], spacing=0, expand=True),
            ft.ProgressRing(value=done / len(sessions), width=54, height=54, stroke_width=7,
                            color="#FFFFFF", bgcolor="#6A6DF0"),
        ], vertical_alignment=ft.CrossAxisAlignment.CENTER), padding=20, bgcolor=C.PRIMARY),
        *[session_card(s, on_click=lambda e, sid=s["id"]: go("workout", session_id=sid)) for s in sessions],
        ft.OutlinedButton("Přidat trénink", icon=ft.Icons.ADD, height=48,
                          on_click=lambda e: go("workout_new"),
                          style=ft.ButtonStyle(color=C.PRIMARY, shape=ft.RoundedRectangleBorder(radius=14))),
        ft.Container(height=16),
    ], spacing=12, scroll=ft.ScrollMode.AUTO, expand=True)
