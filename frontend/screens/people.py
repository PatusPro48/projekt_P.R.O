"""Vyhledávání uživatelských profilů."""
import flet as ft
import api
import config as C
from components.ui import back_bar, card, field, fmt_num, page_title


def _plural_profiles(n: int) -> str:
    if n == 1:
        return "1 profil"
    if 2 <= n <= 4:
        return f"{n} profily"
    return f"{n} profilů"


def _profile_row(u, on_click):
    me = u.get("is_me", False)
    is_friend = u.get("is_friend", False)

    badges = []
    if me:
        badges.append(
            ft.Container(
                ft.Text("Ty", size=11, weight=ft.FontWeight.W_700, color=C.PRIMARY),
                padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                border_radius=10,
                bgcolor=C.PRIMARY_SOFT,
            )
        )
    elif is_friend:
        badges.append(
            ft.Container(
                ft.Text("Přítel", size=11, weight=ft.FontWeight.W_700, color=C.TEAL),
                padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                border_radius=10,
                bgcolor=ft.Colors.with_opacity(0.14, C.TEAL),
            )
        )

    return card(
        ft.Row(
            [
                ft.CircleAvatar(
                    content=ft.Text(
                        u["initials"], size=14, weight=ft.FontWeight.W_700,
                        color=C.PRIMARY if me else C.INK,
                    ),
                    foreground_image_src=u.get("avatar"),
                    bgcolor=C.PRIMARY_SOFT if me else C.BG,
                    radius=22,
                ),
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Text(u["name"], size=15, weight=ft.FontWeight.W_700, color=C.INK),
                                *badges,
                            ],
                            spacing=6,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.Text(
                            f"{u['handle']} • {fmt_num(u['points'])} b.",
                            size=12,
                            color=C.MUTED,
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),
                ft.Icon(ft.Icons.CHEVRON_RIGHT_ROUNDED, size=20, color=C.MUTED),
            ],
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=12,
        on_click=on_click,
    )


def build(state, go, query=""):
    results_col = ft.Column(spacing=10)
    count_label = ft.Text("", size=13, color=C.MUTED)
    clear_btn = ft.IconButton(
        icon=ft.Icons.CLOSE_ROUNDED,
        icon_size=18,
        icon_color=C.MUTED,
        tooltip="Vymazat hledání",
        visible=bool(query),
    )
    search_input = field(
        value=query,
        hint_text="Jméno, @handle nebo iniciály…",
        prefix_icon=ft.Icons.SEARCH_ROUNDED,
        suffix=clear_btn,
        autofocus=False,
    )

    def render(q: str, update=True):
        found = api.search_profiles(q)
        count_label.value = _plural_profiles(len(found))
        clear_btn.visible = bool((q or "").strip())
        if not found:
            results_col.controls = [
                card(
                    ft.Column(
                        [
                            ft.Icon(ft.Icons.SEARCH_OFF_ROUNDED, size=28, color=C.MUTED),
                            ft.Text("Žádný profil nenalezen.", size=14, weight=ft.FontWeight.W_600, color=C.INK),
                            ft.Text("Zkus jiné jméno nebo @handle.", size=12, color=C.MUTED),
                        ],
                        spacing=4,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=20,
                )
            ]
        else:
            def open_profile(u, current_q=q):
                if u.get("is_me"):
                    return lambda e: go(4)
                return lambda e, i=u["initials"], cq=current_q: go(
                    "user", initials=i, back="people", back_kwargs={"query": cq}
                )

            results_col.controls = [_profile_row(u, open_profile(u)) for u in found]

        if update:
            count_label.update()
            clear_btn.update()
            results_col.update()

    def on_change(e):
        render(e.control.value or "")

    def on_clear(e):
        search_input.value = ""
        search_input.update()
        render("")

    search_input.on_change = on_change
    clear_btn.on_click = on_clear
    render(query, update=False)

    return ft.Column(
        [
            back_bar("Zpět na komunitu", lambda e: go(3)),
            page_title("Hledat profily", "Najdi kamarády a ostatní uživatele"),
            search_input,
            count_label,
            results_col,
            ft.Container(height=16),
        ],
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
