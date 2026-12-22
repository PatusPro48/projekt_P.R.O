import flet as ft
import api
import config as C
from components.ui import page_title, card

def build(page):
    return ft.Text("Přehled")

def build(state, go, session_id=None):
    session = api.get_session(session_id) if session_id else None
    workout_title = session["title"] if session else api.get_today()["title"]
    exercises = session["exercises"] if session else api.get_exercises()
    bar = ft.ProgressBar(value=0, color=C.PRIMARY, bgcolor=C.PRIMARY_SOFT, height=8, border_radius=4)
    counter = ft.Text(f"0 / {len(exercises)} cviků", size=13, color=C.MUTED)
    boxes = []

    def changed(e):
        n = sum(1 for b in boxes if b.value)
        bar.value = n / len(boxes)
        counter.value = f"{n} / {len(boxes)} cviků"
        bar.update()
        counter.update()

    def finish(e):
        if session_id:
            api.set_session_status(session_id, "done")
            go(1)
        else:
            go(0)

    for name, sets in exercises:
        boxes.append(ft.Checkbox(label=f"{name}   {sets}", value=False, on_change=changed,
                                 active_color=C.PRIMARY))

    return ft.Column([
        page_title("Záznam", workout_title),
        card(ft.Column([ft.Row([ft.Text("Postup", weight=ft.FontWeight.W_700, color=C.INK), counter],
                               alignment=ft.MainAxisAlignment.SPACE_BETWEEN), bar], spacing=10)),
        card(ft.Column(boxes, spacing=4), padding=12),
        ft.Button("Dokončit trénink", height=50, on_click=finish,
                  style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                       shape=ft.RoundedRectangleBorder(radius=14))),
        ft.Container(height=16),
    ], spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)
