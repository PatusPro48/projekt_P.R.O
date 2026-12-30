"""Profil uživatele."""
from pathlib import Path
import flet as ft
import api
import config as C
from components.ui import page_title, card, section_title
from components.session_card import session_card
from components.avatar_cropper import open_avatar_cropper

ACH_ICONS = {
    "streak": ft.Icons.LOCAL_FIRE_DEPARTMENT, "run": ft.Icons.DIRECTIONS_RUN,
    "social": ft.Icons.GROUPS, "trophy": ft.Icons.EMOJI_EVENTS,
    "early": ft.Icons.WB_SUNNY_OUTLINED, "weights": ft.Icons.FITNESS_CENTER,
}


def _field(**kw):
    return ft.TextField(border_radius=14, bgcolor=C.SURFACE, border_color="transparent", **kw)


def _identity(p, state):
    """Avatar (s importem fotky), jméno, bio a úprava profilu."""
    picker = getattr(state, "_avatar_picker", None)
    if picker is None:
        picker = ft.FilePicker()
        state._avatar_picker = picker

    avatar_circle = ft.CircleAvatar(
        content=ft.Text(p["initials"], size=26, weight=ft.FontWeight.W_800, color=C.PRIMARY),
        foreground_image_src=p.get("avatar"),
        bgcolor=C.PRIMARY_SOFT,
        radius=44,
    )
    error = ft.Text("", color=C.STREAK, size=12, text_align=ft.TextAlign.CENTER, visible=False)
    remove_btn = ft.TextButton(
        "Odebrat fotku",
        icon=ft.Icons.DELETE_OUTLINE,
        visible=bool(p.get("avatar")),
        style=ft.ButtonStyle(color=C.STREAK),
    )
    col = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    def set_avatar(data):
        p.update(api.update_profile(avatar=data))
        if state.user is not None:
            state.user["avatar"] = data
        avatar_circle.foreground_image_src = data
        remove_btn.visible = bool(data)
        error.visible = False
        col.update()

    async def pick_photo(e):
        try:
            files = await picker.pick_files(
                dialog_title="Vybrat profilovou fotku",
                file_type=ft.FilePickerFileType.CUSTOM,
                allowed_extensions=["png", "jpg", "jpeg", "webp", "gif"],
                allow_multiple=False,
                with_data=True,
            )
            if not files:
                return
            f = files[0]
            data = f.bytes or (Path(f.path).read_bytes() if f.path else None)
            if not data:
                raise ValueError("Nepodařilo se načíst soubor.")
            open_avatar_cropper(e.page, data, on_confirm=set_avatar)
        except Exception as ex:
            error.value = f"Fotku se nepodařilo nahrát: {ex}"
            error.visible = True
            col.update()

    remove_btn.on_click = lambda e: set_avatar(None)

    avatar = ft.Stack(
        [
            ft.Container(content=avatar_circle, on_click=pick_photo, border_radius=44,
                         tooltip="Změnit profilovou fotku"),
            ft.Container(
                content=ft.Icon(ft.Icons.CAMERA_ALT_ROUNDED, size=16, color="#FFFFFF"),
                width=30, height=30, border_radius=15, bgcolor=C.PRIMARY,
                border=ft.Border.all(2, C.BG),
                alignment=ft.Alignment.CENTER,
                right=0, bottom=0,
                on_click=pick_photo,
                tooltip="Nahrát fotku",
            ),
        ],
        width=88, height=88,
    )

    def render(editing=False):
        error.visible = False
        remove_btn.visible = bool(p.get("avatar"))
        if editing:
            name = _field(label="Jméno", value=p["name"])
            bio = _field(label="O mně", value=p["bio"], multiline=True, min_lines=2, max_lines=3)

            def save(e):
                new_name = name.value.strip() or p["name"]
                p.update(api.update_profile(name=new_name, bio=bio.value.strip()))
                state.user["name"] = new_name.split()[0]      # pozdrav na domovské stránce
                render()
                col.update()

            col.controls = [
                avatar,
                ft.Row([
                    ft.TextButton("Změnit fotku", icon=ft.Icons.PHOTO_LIBRARY_OUTLINED,
                                  on_click=pick_photo, style=ft.ButtonStyle(color=C.PRIMARY)),
                    remove_btn,
                ], alignment=ft.MainAxisAlignment.CENTER, wrap=True),
                error,
                name, bio,
                ft.Row([ft.TextButton("Zrušit", on_click=lambda e: (render(), col.update())),
                        ft.Button("Uložit", on_click=save,
                                  style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF"))],
                       alignment=ft.MainAxisAlignment.CENTER),
            ]
        else:
            col.controls = [
                avatar,
                error,
                ft.Text(p["name"], size=22, weight=ft.FontWeight.W_800, color=C.INK,
                        text_align=ft.TextAlign.CENTER),
                ft.Text(f"{p['handle']} • {p['joined']}", size=13, color=C.MUTED,
                        text_align=ft.TextAlign.CENTER),
                ft.Text(p["bio"], size=14, color=C.INK, text_align=ft.TextAlign.CENTER),
                ft.OutlinedButton("Upravit profil", icon=ft.Icons.EDIT_OUTLINED,
                                  on_click=lambda e: (render(True), col.update()),
                                  style=ft.ButtonStyle(color=C.PRIMARY,
                                                       shape=ft.RoundedRectangleBorder(radius=14))),
            ]

    render()
    return ft.Container(content=col, alignment=ft.Alignment.CENTER)


def _exercise_levels(levels):
    """Výběr cviku v dropdownu a úroveň uživatele pro vybraný cvik."""
    detail = ft.Container()

    def show(name):
        lv = levels[name]
        detail.content = ft.Container(
            padding=18, border_radius=22, bgcolor=C.PRIMARY,
            content=ft.Column([
                ft.Row([
                    ft.Column([ft.Text(name, size=13, color="#C9CAFB"),
                               ft.Text(f"Úroveň {lv['level']}", size=28, weight=ft.FontWeight.W_800,
                                       color="#FFFFFF")], spacing=0),
                    ft.Container(ft.Text(lv["title"], size=12, weight=ft.FontWeight.W_700, color=C.PRIMARY),
                                 padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                                 bgcolor="#FFFFFF", border_radius=20),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.ProgressBar(value=lv["progress"], color="#FFFFFF", bgcolor="#6A6DF0",
                               height=8, border_radius=4),
                ft.Row([ft.Text(f"Osobní rekord: {lv['best']}", size=12, color="#C9CAFB"),
                        ft.Text(f"Další úroveň: {lv['next']}", size=12, color="#C9CAFB")],
                       alignment=ft.MainAxisAlignment.SPACE_BETWEEN, wrap=True),
            ], spacing=12))

    def on_select(e):
        show(e.control.value)
        detail.update()

    first = next(iter(levels))
    show(first)
    dropdown = ft.Dropdown(
        value=first, options=[ft.DropdownOption(key=n, text=n) for n in levels],
        on_select=on_select, label="Cvik", border_radius=14, filled=True,
        fill_color=C.SURFACE, border_color="transparent")
    return ft.Column([section_title("Úroveň podle cviku"), dropdown, detail], spacing=10)


def _stat(value, label):
    return ft.Container(
        expand=True,
        content=card(ft.Column([ft.Text(f"{value:,}".replace(",", " "), size=22,
                                        weight=ft.FontWeight.W_800, color=C.INK),
                                ft.Text(label, size=12, color=C.MUTED)],
                               horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
                     padding=14))


def _activity(data):
    top = max(m for _, m in data) or 1

    def bar(day, minutes):
        h = max(6, int(84 * minutes / top)) if minutes else 6
        return ft.Column([
            ft.Container(width=26, height=h, border_radius=8, bgcolor=C.PRIMARY if minutes else C.BG),
            ft.Text(day, size=12, color=C.MUTED)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    return card(ft.Column([
        ft.Row([ft.Text("Aktivita týdne", size=15, weight=ft.FontWeight.W_700, color=C.INK),
                ft.Text(f"{sum(m for _, m in data)} min", size=13, color=C.MUTED)],
               alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([bar(d, m) for d, m in data], alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
               vertical_alignment=ft.CrossAxisAlignment.END),
    ], spacing=16))


def _badge(a):
    on = a["unlocked"]
    color = C.GOLD if on else C.MUTED
    return ft.Container(
        width=104, padding=12, border_radius=18, bgcolor=C.SURFACE,
        opacity=1 if on else 0.5, tooltip=a["desc"],
        content=ft.Column([
            ft.Container(ft.Icon(ACH_ICONS[a["kind"]], color=color, size=24), width=48, height=48,
                         border_radius=24, bgcolor=ft.Colors.with_opacity(0.18, color),
                         alignment=ft.Alignment.CENTER),
            ft.Text(a["title"], size=12, weight=ft.FontWeight.W_700, color=C.INK,
                    text_align=ft.TextAlign.CENTER)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8))


def _setting(icon, label, trailing):
    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=8, vertical=4),
        content=ft.Row([ft.Icon(icon, color=C.PRIMARY, size=20),
                        ft.Text(label, expand=True, size=15, color=C.INK), trailing],
                       spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER))


def build(state, go):
    p = api.get_profile()
    ach = api.get_achievements()
    recent = [s for s in api.get_sessions() if s["status"] == "done"][-3:]

    settings = card(
        ft.Column([
            _setting(ft.Icons.NOTIFICATIONS_NONE, "Oznámení", ft.Switch(value=True, active_color=C.PRIMARY)),
            _setting(
                ft.Icons.DARK_MODE_OUTLINED if C.DARK else ft.Icons.LIGHT_MODE_OUTLINED,
                "Tmavý režim",
                ft.Switch(
                    value=C.DARK,
                    active_color=C.PRIMARY,
                    on_change=lambda e: state.toggle_theme() if state.toggle_theme else None,
                ),
            ),
        ], spacing=4),
        padding=8)

    return ft.Column([
        page_title("Profil"),
        _identity(p, state),
        ft.Row([_stat(p["streak"], "dní v řadě"), _stat(p["workouts"], "tréninků"),
                _stat(p["points"], "bodů")], spacing=10),
        _exercise_levels(api.get_exercise_levels()),
        _activity(api.get_activity()),
        ft.Row([ft.Text("Úspěchy", size=18, weight=ft.FontWeight.W_700, color=C.INK),
                ft.Text(f"{sum(a['unlocked'] for a in ach)} z {len(ach)}", size=13, color=C.MUTED)],
               alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([_badge(a) for a in ach], wrap=True, spacing=10, run_spacing=10),
        section_title("Poslední tréninky"),
        *[session_card(s) for s in recent],
        section_title("Nastavení"),
        settings,
        ft.OutlinedButton("Odhlásit se", icon=ft.Icons.LOGOUT, height=48,
                          on_click=lambda e: state.logout(),
                          style=ft.ButtonStyle(color=C.STREAK, shape=ft.RoundedRectangleBorder(radius=14))),
        ft.Container(height=16),
    ], spacing=16, scroll=ft.ScrollMode.AUTO, expand=True)