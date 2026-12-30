"""Challenge: přehled, detail a malý žebříček u každé challenge."""
import flet as ft
import api
import config as C
from components.ui import ICONS, card, page_title, section_title, challenge_card, fmt_num
from components.leaderboard_row import leaderboard_row


def _chip(icon, text):
    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=12, vertical=8), border_radius=20, bgcolor=C.SURFACE,
        content=ft.Row([ft.Icon(icon, size=16, color=C.PRIMARY), ft.Text(text, size=12, color=C.INK)],
                       spacing=6, tight=True))


def _detail(c, board, go, join, on_delete):
    color = c["color"]
    pct = int(c["progress"] * 100)
    ring = ft.Stack([
        ft.ProgressRing(value=c["progress"], width=92, height=92, stroke_width=10, color=color, bgcolor=C.BG),
        ft.Container(ft.Text(f"{pct} %", size=18, weight=ft.FontWeight.W_800, color=C.INK),
                     width=92, height=92, alignment=ft.Alignment.CENTER),
    ])
    hero = card(ft.Column([
        ft.Row([
            ft.Container(ft.Icon(ICONS[c["kind"]], color=color, size=24), width=48, height=48,
                         border_radius=16, bgcolor=ft.Colors.with_opacity(0.14, color),
                         alignment=ft.Alignment.CENTER),
            ft.Column([ft.Text(c["title"], size=20, weight=ft.FontWeight.W_800, color=C.INK),
                       ft.Text(c["subtitle"], size=13, color=C.MUTED)], spacing=0, expand=True),
        ], spacing=12),
        ft.Row([
            ft.Column([ft.Text(f"{fmt_num(c['my_value'])} / {fmt_num(c['goal_value'])} {c['unit']}",
                               size=20, weight=ft.FontWeight.W_800, color=C.INK),
                       ft.Text("tvůj postup" if c["joined"] else "cíl challenge", size=12, color=C.MUTED)],
                      spacing=0, expand=True),
            ring,
        ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
    ], spacing=16), padding=20)

    chips = ft.Row([_chip(ft.Icons.SCHEDULE, c["time_label"]),
                    _chip(ft.Icons.GROUPS_OUTLINED, f"Účastníci: {c['participants']}"),
                    _chip(ft.Icons.CALENDAR_MONTH_OUTLINED, c["period"])],
                   wrap=True, spacing=8, run_spacing=8)

    about = card(ft.Column([
        ft.Text("O challenge", size=15, weight=ft.FontWeight.W_700, color=C.INK),
        ft.Text(c["description"], size=14, color=C.INK),
        *[ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, size=16, color=color),
                  ft.Text(r, size=13, color=C.MUTED, expand=True)],
                 vertical_alignment=ft.CrossAxisAlignment.START, spacing=8) for r in c["rules"]],
    ], spacing=10))

    if board:
        rows = [
            leaderboard_row(
                *r, unit=c["unit"],
                on_click=(lambda e: go(4)) if r[4] else (
                    lambda e, i=r[2], cid=c["id"]: go(
                        "user", initials=i, back="challenges", back_kwargs={"challenge_id": cid}
                    )
                ),
            ) for r in board
        ]
    else:
        rows = [ft.Text("Zatím nikdo nezačal, buď první.", size=13, color=C.MUTED)]
    leaderboard = ft.Column([section_title("Žebříček"), card(ft.Column(rows, spacing=2), padding=8)],
                            spacing=10)

    cta = (ft.Button("Zapsat trénink", icon=ft.Icons.EDIT_NOTE, height=50, on_click=lambda e: go(2),
                     style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                          shape=ft.RoundedRectangleBorder(radius=14)))
           if c["joined"] else
           ft.Button("Připojit se", icon=ft.Icons.ADD, height=50, on_click=lambda e: join(c["id"]),
                     style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                          shape=ft.RoundedRectangleBorder(radius=14))))
    delete_btn = ft.OutlinedButton(
        "Smazat challenge", icon=ft.Icons.DELETE_OUTLINE, height=48,
        on_click=lambda e: on_delete(e, c),
        style=ft.ButtonStyle(color=C.STREAK, shape=ft.RoundedRectangleBorder(radius=14)),
    )
    return [hero, chips, about, leaderboard, cta, delete_btn, ft.Container(height=16)]


def build(state, go, challenge_id=None):
    root = ft.Column(spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)

    def show_list(update=True):
        items = api.get_challenges()
        mine = [c for c in items if c["joined"]]
        other = [c for c in items if not c["joined"]]

        def cards(cs):
            return [challenge_card(c, width=None, on_click=lambda e, i=c["id"]: show_detail(i)) for c in cs]

        root.controls = [
                        ft.Row([page_title("Challenge", "Soutěž s kamarády"),
                    ft.Button("Nová", icon=ft.Icons.ADD, on_click=lambda e: go("challenge_new"),
                              style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                                   shape=ft.RoundedRectangleBorder(radius=14)))],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            section_title("Moje challenge"),
            *(cards(mine) or [ft.Text("Zatím nejsi v žádné challenge.", size=13, color=C.MUTED)]),
            *([section_title("K dispozici"), *cards(other)] if other else []),
            ft.Container(height=16),
        ]
        if update:
            root.update()

    def show_detail(cid, update=True):
        c = api.get_challenge(cid)
        root.controls = [
            ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=C.INK, on_click=lambda e: show_list()),
                    ft.Text("Všechny challenge", size=14, color=C.MUTED)], spacing=0),
            *_detail(c, api.get_challenge_board(cid), go, join, confirm_delete),
        ]
        if update:
            root.update()

    def join(cid):
        api.join_challenge(cid)
        show_detail(cid)

    def confirm_delete(e, c):
        def cancel(ev):
            ev.page.pop_dialog()

        def do_delete(ev):
            ev.page.pop_dialog()
            api.delete_challenge(c["id"])
            show_list()

        dialog = ft.AlertDialog(
            title=ft.Text("Smazat challenge?"),
            content=ft.Text(f"Opravdu chceš smazat „{c['title']}“? Tuto akci nelze vrátit."),
            actions=[
                ft.TextButton("Zrušit", on_click=cancel),
                ft.Button("Smazat", on_click=do_delete,
                          style=ft.ButtonStyle(bgcolor=C.STREAK, color="#FFFFFF")),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        e.page.show_dialog(dialog)

    if challenge_id:
        show_detail(challenge_id, update=False)
    else:
        show_list(update=False)
    return root