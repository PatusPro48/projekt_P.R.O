"""FIT – vstupní bod aplikace.   Spuštění: python main.py"""
import flet as ft
import config as C
from state import AppState
from screens import login, home, planner, log, social, profile, challenge, challenge_create, workout_create, workout_detail, leaderboard, user_profile

# (modul obrazovky, popisek, ikona, ikona když je vybráno)
TABS = [
    (home, "Domů", ft.Icons.HOME_OUTLINED, ft.Icons.HOME),
    (planner, "Plán", ft.Icons.CALENDAR_MONTH_OUTLINED, ft.Icons.CALENDAR_MONTH),
    (log, "Záznam", ft.Icons.EDIT_NOTE_OUTLINED, ft.Icons.EDIT_NOTE),
    (social, "Sociální", ft.Icons.GROUPS_OUTLINED, ft.Icons.GROUPS),
    (profile, "Profil", ft.Icons.PERSON_OUTLINE, ft.Icons.PERSON),
]

# obrazovky mimo spodní lištu: název -> (modul, která záložka zůstane zvýrazněná)
ROUTES = {
    "challenges": (challenge, 3),
    "challenge_new": (challenge_create, 3),
    "leaderboard": (leaderboard, 3),
    "user": (user_profile, 3),
    "workout_new": (workout_create, 1),
    "workout": (workout_detail, 1),
}

# skupiny položek do dropdown menu ve spodní liště: (nadpis sekce, [(cíl, popisek, ikona), ...])
NAV_GROUPS = [
    ("Hlavní", [
        (0, "Domů", ft.Icons.HOME_OUTLINED),
        (2, "Záznam tréninku", ft.Icons.EDIT_NOTE_OUTLINED),
    ]),
    ("Tréninky", [
        (1, "Plán týdne", ft.Icons.CALENDAR_MONTH_OUTLINED),
        ("workout_new", "Nový trénink", ft.Icons.ADD_CIRCLE_OUTLINE),
        ("workout", "Detail tréninku", ft.Icons.FITNESS_CENTER),
    ]),
    ("Komunita", [
        (3, "Sociální přehled", ft.Icons.GROUPS_OUTLINED),
        ("leaderboard", "Žebříčky podle cviku", ft.Icons.LEADERBOARD_OUTLINED),
        ("challenges", "Všechny challenge", ft.Icons.EMOJI_EVENTS_OUTLINED),
        ("challenge_new", "Nová challenge", ft.Icons.FLAG_OUTLINED),
    ]),
    ("Účet", [
        (4, "Profil a nastavení", ft.Icons.PERSON_OUTLINE),
    ]),
]


def _build_nav_menu(current, navigate, logout, toggle_theme):
    items = []
    for idx, (group_title, entries) in enumerate(NAV_GROUPS):
        if idx > 0:
            items.append(ft.PopupMenuItem(height=8, disabled=True, content=ft.Divider(height=1)))
        items.append(
            ft.PopupMenuItem(
                height=26,
                disabled=True,
                content=ft.Text(group_title.upper(), size=11, weight=ft.FontWeight.W_700, color=C.MUTED),
            )
        )
        for target, label, icon in entries:
            active = target == current
            color = C.PRIMARY if active else C.INK
            items.append(
                ft.PopupMenuItem(
                    height=42,
                    on_click=lambda e, t=target: navigate(t),
                    content=ft.Row(
                        [
                            ft.Icon(icon, size=18, color=color),
                            ft.Text(
                                label,
                                size=14,
                                weight=ft.FontWeight.W_700 if active else ft.FontWeight.W_500,
                                color=color,
                                expand=True,
                            ),
                            ft.Icon(ft.Icons.CHECK, size=16, color=C.PRIMARY) if active else ft.Container(width=16),
                        ],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                )
            )
    items.append(ft.PopupMenuItem(height=8, disabled=True, content=ft.Divider(height=1)))
    items.append(
        ft.PopupMenuItem(
            height=42,
            on_click=lambda e: toggle_theme(),
            content=ft.Row(
                [
                    ft.Icon(
                        ft.Icons.LIGHT_MODE_OUTLINED if C.DARK else ft.Icons.DARK_MODE_OUTLINED,
                        size=18,
                        color=C.INK,
                    ),
                    ft.Text(
                        "Světlý režim" if C.DARK else "Tmavý režim",
                        size=14,
                        weight=ft.FontWeight.W_500,
                        color=C.INK,
                        expand=True,
                    ),
                ],
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )
    )
    items.append(
        ft.PopupMenuItem(
            height=42,
            on_click=lambda e: logout(),
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.LOGOUT, size=18, color=C.STREAK),
                    ft.Text("Odhlásit se", size=14, weight=ft.FontWeight.W_500, color=C.STREAK, expand=True),
                ],
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )
    )
    return items


def _nav_item(icon, label, active, on_click=None, expand=True):
    color = C.PRIMARY if active else C.MUTED
    return ft.Container(
        expand=expand,
        on_click=on_click,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            [
                ft.Container(
                    ft.Icon(icon, size=20, color=color),
                    width=44,
                    height=30,
                    border_radius=15,
                    bgcolor=C.PRIMARY_SOFT if active else "transparent",
                    alignment=ft.Alignment.CENTER,
                ),
                ft.Text(
                    label,
                    size=11,
                    color=color,
                    weight=ft.FontWeight.W_700 if active else ft.FontWeight.W_500,
                    max_lines=1,
                    no_wrap=True,
                ),
            ],
            spacing=2,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def main(page: ft.Page):
    page.title = "FIT"
    page.bgcolor = C.BG
    page.padding = 0
    page.theme = ft.Theme(color_scheme_seed=C.PRIMARY)
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 390
    page.window.height = 800

    state = AppState()
    root = ft.Container(expand=True)          # sem se vkládá aktuální obrazovka
    page.add(ft.SafeArea(root, expand=True))

    def apply_theme():
        page.bgcolor = C.BG
        page.theme = ft.Theme(color_scheme_seed=C.PRIMARY)
        page.theme_mode = ft.ThemeMode.DARK if C.DARK else ft.ThemeMode.LIGHT

    def show_login():
        state.user = None
        apply_theme()
        page.bottom_appbar = None
        page.navigation_bar = None
        root.content = login.build(on_login=show_app)
        page.update()

    def show_app(user):
        state.user = user
        body = ft.Container(expand=True, padding=ft.Padding.only(left=18, right=18, top=12))
        current_route = {"target": 0, "kw": {}}
        nav_row = ft.Row(
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )
        menu_btn = ft.PopupMenuButton(
            tooltip="Podrobná navigace",
            bgcolor=C.SURFACE,
            menu_position=ft.PopupMenuPosition.OVER,
            shape=ft.RoundedRectangleBorder(radius=16),
            padding=0,
            elevation=4,
            items=[],
        )
        bottom_bar = ft.BottomAppBar(
            bgcolor=C.SURFACE,
            elevation=8,
            padding=ft.Padding.symmetric(horizontal=4, vertical=6),
            content=nav_row,
        )

        def toggle_theme():
            C.set_dark_mode(not C.DARK)
            apply_theme()
            menu_btn.bgcolor = C.SURFACE
            bottom_bar.bgcolor = C.SURFACE
            navigate(current_route["target"], **current_route["kw"])

        def navigate(target, **kw):
            """target = číslo záložky, nebo název z ROUTES; kw se předá obrazovce."""
            current_route["target"] = target
            current_route["kw"] = kw
            module, tab = ROUTES[target] if isinstance(target, str) else (TABS[target][0], target)
            state.tab = tab
            is_subroute = isinstance(target, str)
            menu_btn.items = _build_nav_menu(target, navigate, show_login, toggle_theme)
            menu_btn.content = _nav_item(ft.Icons.MENU, "Menu", is_subroute, expand=False)
            nav_row.controls = [
                *[
                    _nav_item(
                        si if i == tab else ic,
                        lbl,
                        i == tab,
                        on_click=lambda e, idx=i: navigate(idx),
                    )
                    for i, (_, lbl, ic, si) in enumerate(TABS)
                ],
                ft.Container(expand=True, alignment=ft.Alignment.CENTER, content=menu_btn),
            ]
            body.content = module.build(state, navigate, **kw)
            page.update()

        state.toggle_theme = toggle_theme
        root.content = body
        page.bottom_appbar = bottom_bar
        page.navigation_bar = None
        navigate(0)

    state.logout = show_login
    show_login()


if __name__ == "__main__":
    ft.run(main)