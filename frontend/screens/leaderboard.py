"""Žebříčky podle cviku s výběrem v dropdownu."""
import flet as ft
import api
import config as C
from components.ui import card, fmt_num, page_title, section_title
from components.leaderboard_row import leaderboard_row


def _podium_slot(row, unit, color, height, on_click=None):
    pos, name, initials, value, me = row
    short_name = name.replace(" (ty)", "")
    return ft.Container(
        on_click=on_click,
        border_radius=14,
        content=ft.Column(
            [
                ft.CircleAvatar(
                    content=ft.Text(initials, size=14, weight=ft.FontWeight.W_800,
                                    color=C.PRIMARY if me else C.INK),
                    bgcolor=C.PRIMARY_SOFT if me else C.BG,
                    radius=22 if pos == "1" else 19,
                ),
                ft.Text(short_name, size=12,
                        weight=ft.FontWeight.W_700 if me else ft.FontWeight.W_600,
                        color=C.INK, text_align=ft.TextAlign.CENTER),
                ft.Text(f"{fmt_num(value)} {unit}", size=11, color=C.MUTED),
                ft.Container(
                    ft.Text(pos, size=18, weight=ft.FontWeight.W_800, color="#FFFFFF"),
                    width=72,
                    height=height,
                    bgcolor=color,
                    border_radius=ft.BorderRadius.only(top_left=12, top_right=12),
                    alignment=ft.Alignment.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
        ),
    )


def _my_summary(title, rows, unit):
    me_row = next((r for r in rows if r[4]), None)
    if not me_row:
        return ft.Container()
    pos, _name, _initials, value, _me = me_row
    leader_val = rows[0][3]
    diff = leader_val - value
    hint = "Vedeš žebříček!" if pos == "1" else f"{fmt_num(diff)} {unit} na 1. místo"
    return ft.Container(
        padding=18,
        border_radius=22,
        bgcolor=C.PRIMARY,
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(title, size=13, color="#C9CAFB"),
                        ft.Text(f"{pos}. místo", size=28, weight=ft.FontWeight.W_800, color="#FFFFFF"),
                        ft.Text(hint, size=12, color="#C9CAFB"),
                    ],
                    spacing=2,
                    expand=True,
                ),
                ft.Container(
                    ft.Text(f"{fmt_num(value)} {unit}", size=15, weight=ft.FontWeight.W_800, color=C.PRIMARY),
                    padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                    bgcolor="#FFFFFF",
                    border_radius=20,
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def build(state, go, exercise=None):
    boards = api.get_exercise_leaderboards()
    keys = list(boards.keys())
    selected = exercise if exercise in boards else keys[0]

    content = ft.Column(spacing=14)

    def render(name, update=True):
        data = boards[name]
        rows = data["rows"]
        unit = data["unit"]

        def open_user(initials, me, exercise_name=name):
            if me:
                return lambda e: go(4)
            return lambda e, i=initials, ex=exercise_name: go(
                "user", initials=i, back="leaderboard", back_kwargs={"exercise": ex}
            )

        items = [_my_summary(name, rows, unit)]
        if len(rows) >= 3:
            podium = card(
                ft.Row(
                    [
                        _podium_slot(rows[1], unit, C.SILVER, 54, open_user(rows[1][2], rows[1][4])),
                        _podium_slot(rows[0], unit, C.GOLD, 76, open_user(rows[0][2], rows[0][4])),
                        _podium_slot(rows[2], unit, C.BRONZE, 42, open_user(rows[2][2], rows[2][4])),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                    vertical_alignment=ft.CrossAxisAlignment.END,
                ),
                padding=ft.Padding.only(left=12, right=12, top=16, bottom=0),
            )
            items.append(podium)

        items.append(section_title("Pořadí"))
        if rows:
            items.append(card(ft.Column([
                leaderboard_row(*r, unit=unit, on_click=open_user(r[2], r[4])) for r in rows
            ], spacing=2), padding=8))
        else:
            items.append(card(ft.Text("Pro tento cvik zatím nejsou žádné záznamy.", size=13, color=C.MUTED)))

        content.controls = items
        if update:
            content.update()

    def on_select(e):
        render(e.control.value)

    dropdown = ft.Dropdown(
        label="Cvik",
        value=selected,
        options=[ft.DropdownOption(key=k, text=k) for k in keys],
        on_select=on_select,
        border_radius=14,
        filled=True,
        fill_color=C.SURFACE,
        border_color="transparent",
    )

    render(selected, update=False)

    return ft.Column(
        [
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=C.INK, on_click=lambda e: go(3)),
                ft.Text("Zpět", size=14, color=C.MUTED),
            ], spacing=0),
            page_title("Žebříčky", "Porovnej se s kamarády"),
            dropdown,
            content,
            ft.Container(height=16),
        ],
        spacing=14,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
