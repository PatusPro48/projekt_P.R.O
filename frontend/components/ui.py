"""Společné stavební prvky: karta, nadpis sekce, karta challenge, ikony."""
import flet as ft
import config as C

ICONS = {
    "push": ft.Icons.FITNESS_CENTER, "run": ft.Icons.DIRECTIONS_RUN, "time": ft.Icons.TIMER,
    "legs": ft.Icons.DIRECTIONS_WALK, "upper": ft.Icons.FITNESS_CENTER,
    "cardio": ft.Icons.FAVORITE_BORDER, "rest": ft.Icons.BEDTIME_OUTLINED,
}


def fmt_num(v):
    """1234 -> '1 234', 4.5 -> '4,5'."""
    if isinstance(v, float) and not v.is_integer():
        return f"{v:.1f}".replace(".", ",")
    return f"{int(v):,}".replace(",", " ")


def card(content, padding=16, bgcolor=None, on_click=None):
    return ft.Container(content=content, padding=padding,
                        bgcolor=C.SURFACE if bgcolor is None else bgcolor,
                        border_radius=20, on_click=on_click)


def section_title(text, action=None, on_action=None):
    return ft.Row(
        [ft.Text(text, size=18, weight=ft.FontWeight.W_700, color=C.INK),
         ft.TextButton(action, on_click=on_action, style=ft.ButtonStyle(color=C.PRIMARY))
         if action else ft.Container()],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )


def page_title(text, subtitle=None):
    items = [ft.Text(text, size=26, weight=ft.FontWeight.W_800, color=C.INK)]
    if subtitle:
        items.append(ft.Text(subtitle, size=13, color=C.MUTED))
    return ft.Column(items, spacing=0)


def challenge_card(c, width=220, on_click=None):
    color = c["color"]
    return ft.Container(
        width=width, padding=16, bgcolor=C.SURFACE, border_radius=20, on_click=on_click,
        content=ft.Column([
            ft.Container(ft.Icon(ICONS[c["kind"]], color=color, size=22), width=42, height=42,
                         border_radius=14, bgcolor=ft.Colors.with_opacity(0.14, color),
                         alignment=ft.Alignment.CENTER),
            ft.Text(c["title"], size=16, weight=ft.FontWeight.W_700, color=C.INK),
            ft.Text(c["subtitle"], size=12, color=C.MUTED),
            ft.ProgressBar(value=c["progress"], color=color, bgcolor=C.BG, height=8, border_radius=4),
            ft.Row([ft.Text(f"{int(c['progress'] * 100)} %", size=12,
                            weight=ft.FontWeight.W_700, color=C.INK),
                    ft.Text(c["time_label"], size=12, color=C.MUTED)],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ], spacing=8),
    )