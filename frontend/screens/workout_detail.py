"""Detail tréninku: přehled, seznam cviků a změna stavu."""
import flet as ft
import api
import config as C
from components.ui import ICONS, card, section_title


def _chip(icon, text):
    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        border_radius=20,
        bgcolor=C.SURFACE,
        content=ft.Row(
            [ft.Icon(icon, size=16, color=C.PRIMARY), ft.Text(text, size=12, color=C.INK)],
            spacing=6,
            tight=True,
        ),
    )


def _plural_exercises(n: int) -> str:
    if n == 1:
        return "1 cvik"
    if 2 <= n <= 4:
        return f"{n} cviky"
    return f"{n} cviků"


def _render_detail(s, go, toggle_status):
    done = s["status"] == "done"
    exercises = s.get("exercises", [])
    kind_label = next((lbl for lbl, k in api.get_workout_types() if k == s["kind"]), "Trénink")
    status_text = "Hotovo" if done else "Naplánováno"
    status_color = C.TEAL if done else C.PRIMARY

    hero = card(
        ft.Column([
            ft.Row([
                ft.Container(
                    ft.Icon(ICONS[s["kind"]], color=C.PRIMARY, size=24),
                    width=48, height=48, border_radius=16,
                    bgcolor=C.PRIMARY_SOFT, alignment=ft.Alignment.CENTER,
                ),
                ft.Column([
                    ft.Text(s["title"], size=22, weight=ft.FontWeight.W_800, color=C.INK),
                    ft.Text(kind_label, size=13, color=C.MUTED),
                ], spacing=0, expand=True),
                ft.Container(
                    ft.Text(status_text, size=12, weight=ft.FontWeight.W_700, color=status_color),
                    padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                    border_radius=16,
                    bgcolor=ft.Colors.with_opacity(0.12, status_color),
                ),
            ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            ft.Text(s["meta"], size=13, color=C.MUTED),
        ], spacing=10),
        padding=20,
    )

    chips_list = [_chip(ft.Icons.CALENDAR_TODAY_OUTLINED, s["day"])]
    if s.get("duration"):
        chips_list.append(_chip(ft.Icons.SCHEDULE, f"{s['duration']} min"))
    if s.get("difficulty"):
        chips_list.append(_chip(ft.Icons.SPEED, s["difficulty"]))
    if exercises:
        chips_list.append(_chip(ft.Icons.FITNESS_CENTER, _plural_exercises(len(exercises))))
    chips = ft.Row(chips_list, wrap=True, spacing=8, run_spacing=8)

    if exercises:
        ex_rows = [
            ft.Row([
                ft.Container(
                    ft.Text(str(idx + 1), size=13, weight=ft.FontWeight.W_800, color=C.PRIMARY),
                    width=30, height=30, border_radius=10,
                    bgcolor=C.PRIMARY_SOFT, alignment=ft.Alignment.CENTER,
                ),
                ft.Text(name, size=14, weight=ft.FontWeight.W_700, color=C.INK, expand=True),
                ft.Text(detail, size=13, color=C.MUTED),
            ], spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER)
            for idx, (name, detail) in enumerate(exercises)
        ]
        ex_section = ft.Column([
            section_title("Cviky"),
            card(ft.Column(ex_rows, spacing=10), padding=14),
        ], spacing=8)
    else:
        ex_section = ft.Column([
            section_title("Cviky"),
            card(ft.Text("Volný trénink bez seznamu cviků.", size=13, color=C.MUTED), padding=14),
        ], spacing=8)

    controls = [hero, chips, ex_section]

    note = (s.get("note") or "").strip()
    if note:
        controls.append(
            card(ft.Column([
                ft.Text("Poznámka", size=14, weight=ft.FontWeight.W_700, color=C.INK),
                ft.Text(note, size=13, color=C.INK),
            ], spacing=6), padding=14)
        )

    if done:
        controls.append(
            ft.OutlinedButton(
                "Vrátit mezi naplánované",
                icon=ft.Icons.RESTART_ALT,
                height=48,
                on_click=lambda e: toggle_status(s["id"], "planned"),
                style=ft.ButtonStyle(color=C.PRIMARY, shape=ft.RoundedRectangleBorder(radius=14)),
            )
        )
    else:
        if exercises:
            controls.append(
                ft.Button(
                    "Otevřít v záznamu",
                    icon=ft.Icons.EDIT_NOTE,
                    height=50,
                    on_click=lambda e: go(2, session_id=s["id"]),
                    style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                         shape=ft.RoundedRectangleBorder(radius=14)),
                )
            )
        controls.append(
            ft.OutlinedButton(
                "Označit jako hotový",
                icon=ft.Icons.CHECK_CIRCLE_OUTLINE,
                height=48,
                on_click=lambda e: toggle_status(s["id"], "done"),
                style=ft.ButtonStyle(color=C.PRIMARY, shape=ft.RoundedRectangleBorder(radius=14)),
            )
        )

    controls.append(ft.Container(height=16))
    return controls


def build(state, go, session_id=None):
    root = ft.Column(spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)

    def show(sid, update=True):
        s = api.get_session(sid)
        root.controls = [
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=C.INK, on_click=lambda e: go(1)),
                ft.Text("Zpět do plánu", size=14, color=C.MUTED),
            ], spacing=0),
            *_render_detail(s, go, toggle_status),
        ]
        if update:
            root.update()

    def toggle_status(sid, status):
        api.set_session_status(sid, status)
        show(sid)

    if session_id:
        show(session_id, update=False)
    else:
        sessions = api.get_sessions()
        if sessions:
            show(sessions[0]["id"], update=False)
    return root
