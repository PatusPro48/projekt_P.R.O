"""FIT – vstupní bod aplikace.   Spuštění: python main.py"""
import flet as ft
import config as C
from state import AppState
from screens import login, home, planner, log, social, profile

TABS = [
    (home, "Domů", ft.Icons.HOME_OUTLINED, ft.Icons.HOME),
    (planner, "Plán", ft.Icons.CALENDAR_MONTH_OUTLINED, ft.Icons.CALENDAR_MONTH),
    (log, "Záznam", ft.Icons.EDIT_NOTE_OUTLINED, ft.Icons.EDIT_NOTE),
    (social, "Sociální", ft.Icons.GROUPS_OUTLINED, ft.Icons.GROUPS),
    (profile, "Profil", ft.Icons.PERSON_OUTLINE, ft.Icons.PERSON),
]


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

    def show_login():
        state.user = None
        page.navigation_bar = None
        root.content = login.build(on_login=show_app)
        page.update()

    def show_app(user):
        state.user = user
        body = ft.Container(expand=True, padding=ft.Padding.only(left=18, right=18, top=12))

        def navigate(i):
            state.tab = i
            nav.selected_index = i
            body.content = TABS[i][0].build(state, navigate)
            page.update()

        nav = ft.NavigationBar(
            bgcolor=C.SURFACE, indicator_color=C.PRIMARY_SOFT, selected_index=0,
            destinations=[ft.NavigationBarDestination(icon=i, selected_icon=si, label=lbl)
                for _, lbl, i, si in TABS],
            on_change=lambda e: navigate(e.control.selected_index),
        )
        root.content = body
        page.navigation_bar = nav
        navigate(0)

    state.logout = show_login
    show_login()


if __name__ == "__main__":
    ft.run(main)
