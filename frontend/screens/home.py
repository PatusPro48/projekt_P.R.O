import flet as ft
from datetime import date
import api
import config as C
from components.ui import card, section_title, challenge_card
from components.leaderboard_row import leaderboard_row

def build(page):
    return ft.Text("Přehled")

DAYS = ["Pondělí", "Úterý", "Středa", "Čtvrtek", "Pátek", "Sobota", "Neděle"]
MONTHS = ["ledna", "února", "března", "dubna", "května", "června", "července",
          "srpna", "září", "října", "listopadu", "prosince"]


def _header(user):
    d = date.today()
    return ft.Row([
        ft.Row([
            ft.CircleAvatar(content=ft.Text(user["initials"], weight=ft.FontWeight.W_700, color=C.PRIMARY),
                            foreground_image_src=user.get("avatar"),
                            bgcolor=C.PRIMARY_SOFT, radius=22),
            ft.Column([ft.Text(user["name"], size=20, weight=ft.FontWeight.W_800, color=C.INK),
                       ft.Text(f"{DAYS[d.weekday()]} {d.day}. {MONTHS[d.month - 1]}", size=13, color=C.MUTED)],
                      spacing=0),
        ], spacing=12),
        ft.Container(
            ft.Row([ft.Icon(ft.Icons.LOCAL_FIRE_DEPARTMENT, color=C.STREAK, size=20),
                    ft.Text(str(user["streak"]), weight=ft.FontWeight.W_800, color=C.STREAK, size=16)],
                   spacing=4),
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            bgcolor=ft.Colors.with_opacity(0.16, C.STREAK), border_radius=30),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)


def _today_workout(t, go):
    pct = int(t["progress"] * 100)
    ring = ft.Stack([
        ft.ProgressRing(value=t["progress"], width=84, height=84, stroke_width=9,
                        color="#FFFFFF", bgcolor="#6A6DF0"),
        ft.Container(ft.Text(f"{pct} %", size=17, weight=ft.FontWeight.W_800, color="#FFFFFF"),
                     width=84, height=84, alignment=ft.Alignment.CENTER),
    ])
    return ft.Container(
        padding=20, border_radius=26, bgcolor=C.PRIMARY,
        content=ft.Column([
            ft.Text("Dnešní trénink", size=13, color="#C9CAFB"),
            ft.Row([
                ft.Column([ft.Text(t["title"], size=28, weight=ft.FontWeight.W_800, color="#FFFFFF"),
                           ft.Text(t["meta"], size=13, color="#C9CAFB")], spacing=2, expand=True),
                ring,
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            ft.Container(height=6),
            ft.Row([ft.Button("Pokračovat v tréninku", icon=ft.Icons.PLAY_ARROW_ROUNDED,
                              expand=True, height=48, on_click=lambda e: go(2),
                              style=ft.ButtonStyle(bgcolor="#FFFFFF", color=C.PRIMARY,
                                                   shape=ft.RoundedRectangleBorder(radius=14)))]),
        ], spacing=8),
    )


def _week_strip(week):
    def bubble(label, state):
        if state == "done":
            c = ft.Container(ft.Icon(ft.Icons.CHECK, size=18, color="#FFFFFF"), width=38, height=38,
                             border_radius=19, bgcolor=C.PRIMARY, alignment=ft.Alignment.CENTER)
        elif state == "today":
            c = ft.Container(width=38, height=38, border_radius=19,
                             border=ft.Border.all(2.5, C.PRIMARY), bgcolor=C.PRIMARY_SOFT)
        elif state == "rest":
            c = ft.Container(ft.Icon(ft.Icons.BEDTIME_OUTLINED, size=17, color=C.MUTED), width=38,
                             height=38, border_radius=19, bgcolor=C.BG, alignment=ft.Alignment.CENTER)
        else:
            c = ft.Container(width=38, height=38, border_radius=19,
                             border=ft.Border.all(1.5, ft.Colors.with_opacity(0.35, C.MUTED)))
        today = state == "today"
        return ft.Column([c, ft.Text(label, size=12, color=C.INK if today else C.MUTED,
                                     weight=ft.FontWeight.W_700 if today else ft.FontWeight.W_500)],
                         horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    done = sum(1 for _, s in week if s == "done")
    return card(ft.Column([
        ft.Row([ft.Text("Tento týden", size=15, weight=ft.FontWeight.W_700, color=C.INK),
                ft.Text(f"{done} dokončených tréninků", size=13, color=C.MUTED)],
               alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([bubble(d, s) for d, s in week], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
    ], spacing=14))


def build(state, go):
    board = api.get_leaderboard()[:4]
    challenges = api.get_challenges()
    return ft.Column([
        _header(state.user),
        _today_workout(api.get_today(), go),
        _week_strip(api.get_week()),
        ft.Column([
            section_title("Aktivní challenge", "Všechny", lambda e: go("challenges")),
            ft.Row([challenge_card(c, on_click=lambda e, i=c["id"]: go("challenges", challenge_id=i))
                    for c in challenges if c["joined"]],
                   scroll=ft.ScrollMode.HIDDEN, spacing=12),
        ], spacing=10),
        ft.Column([
            section_title("Tento týden s kamarády", "Žebříček", lambda e: go("leaderboard")),
            card(ft.Column([
                leaderboard_row(
                    *r,
                    on_click=(lambda e: go(4)) if r[4] else (lambda e, i=r[2]: go("user", initials=i, back=0)),
                ) for r in board
            ], spacing=2), padding=8),
        ], spacing=10),
        ft.Container(height=16),
    ], spacing=20, scroll=ft.ScrollMode.AUTO, expand=True)