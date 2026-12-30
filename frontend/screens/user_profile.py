"""Veřejný profil jiného uživatele (jen ke čtení)."""
import flet as ft
import api
import config as C
from screens.profile import _stat, _activity, _badge, _exercise_levels


def build(state, go, initials=None, back=3, back_kwargs=None):
    u = api.get_user_profile(initials)
    ach = u["achievements"]
    is_friend = any(i == u["initials"] for _, i in api.get_friends())

    def go_back(e):
        go(back, **(back_kwargs or {}))

    avatar = ft.CircleAvatar(
        content=ft.Text(u["initials"], size=26, weight=ft.FontWeight.W_800, color=C.PRIMARY),
        foreground_image_src=u.get("avatar"),
        bgcolor=C.PRIMARY_SOFT,
        radius=44,
    )

    identity_items = [
        avatar,
        ft.Text(u["name"], size=22, weight=ft.FontWeight.W_800, color=C.INK,
                text_align=ft.TextAlign.CENTER),
        ft.Text(f"{u['handle']} • {u['joined']}", size=13, color=C.MUTED,
                text_align=ft.TextAlign.CENTER),
        ft.Text(u["bio"], size=14, color=C.INK, text_align=ft.TextAlign.CENTER),
    ]
    if is_friend:
        identity_items.append(
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                border_radius=20,
                bgcolor=C.PRIMARY_SOFT,
                content=ft.Row(
                    [
                        ft.Icon(ft.Icons.CHECK_ROUNDED, size=15, color=C.PRIMARY),
                        ft.Text("V přátelích", size=12, weight=ft.FontWeight.W_700, color=C.PRIMARY),
                    ],
                    spacing=4,
                    tight=True,
                ),
            )
        )

    identity = ft.Container(
        content=ft.Column(identity_items, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
        alignment=ft.Alignment.CENTER,
    )

    return ft.Column(
        [
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=C.INK, on_click=go_back),
                ft.Text("Zpět", size=14, color=C.MUTED),
            ], spacing=0),
            identity,
            ft.Row([
                _stat(u["streak"], "dní v řadě"),
                _stat(u["workouts"], "tréninků"),
                _stat(u["points"], "bodů"),
            ], spacing=10),
            _exercise_levels(u["exercise_levels"]),
            _activity(u["activity"]),
            ft.Row([
                ft.Text("Úspěchy", size=18, weight=ft.FontWeight.W_700, color=C.INK),
                ft.Text(f"{sum(a['unlocked'] for a in ach)} z {len(ach)}", size=13, color=C.MUTED),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([_badge(a) for a in ach], wrap=True, spacing=10, run_spacing=10),
            ft.Container(height=16),
        ],
        spacing=16,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
