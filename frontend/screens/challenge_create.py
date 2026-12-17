"""Vytvoření nové challenge."""
from datetime import date, timedelta
import flet as ft
import api
import config as C
from components.ui import card, page_title, section_title

START_OPTIONS = [("Dnes", 0), ("Zítra", 1), ("Za týden", 7)]
LENGTH_OPTIONS = [("7 dní", 7), ("14 dní", 14), ("30 dní", 30)]


def _field(**kw):
    return ft.TextField(border_radius=14, bgcolor=C.SURFACE, border_color="transparent", **kw)


def _dropdown(**kw):
    return ft.Dropdown(border_radius=14, filled=True, fill_color=C.SURFACE, border_color="transparent", **kw)


def build(state, go):
    types = api.get_challenge_types()                 # [(popisek, druh, jednotka)]
    friends = api.get_friends()                       # [(jméno, iniciály)]

    title = _field(label="Název", hint_text="např. 100 kliků denně", max_length=40)
    description = _field(label="Popis (nepovinné)", multiline=True, min_lines=2, max_lines=4)
    activity = _dropdown(label="Typ aktivity", value=types[0][0],
                         options=[ft.DropdownOption(key=t[0], text=t[0]) for t in types])
    goal = _field(label="Cíl", keyboard_type=ft.KeyboardType.NUMBER, suffix=types[0][2])
    start = _dropdown(label="Začátek", value="Dnes", expand=True,
                      options=[ft.DropdownOption(key=n, text=n) for n, _ in START_OPTIONS])
    length = _dropdown(label="Délka", value="7 dní", expand=True,
                       options=[ft.DropdownOption(key=n, text=n) for n, _ in LENGTH_OPTIONS])
    period = ft.Text("", size=13, color=C.MUTED)
    boxes = [ft.Checkbox(label=name, value=False, active_color=C.PRIMARY) for name, _ in friends]
    public = ft.Switch(label="Veřejná (najdou ji i ostatní)", value=False, active_color=C.PRIMARY)

    def dates():
        s = date.today() + timedelta(days=dict(START_OPTIONS)[start.value])
        n = dict(LENGTH_OPTIONS)[length.value]
        return s, n, s + timedelta(days=n - 1)

    def refresh_period(update=True):
        s, n, e = dates()
        period.value = f"Období: {s.day}. {s.month}. – {e.day}. {e.month}. ({length.value})"
        if update:
            period.update()

    def on_activity(e):
        goal.suffix = next(t[2] for t in types if t[0] == activity.value)
        goal.update()

    def on_dates(e):
        refresh_period()

    activity.on_select = on_activity
    start.on_select = on_dates
    length.on_select = on_dates
    refresh_period(update=False)

    def create(e):
        ok = True
        if not (title.value or "").strip():
            title.error, ok = "Zadej název", False
        else:
            title.error = None
        try:
            value = float((goal.value or "").replace(",", ".").replace(" ", ""))
            if value <= 0:
                raise ValueError
            value = int(value) if value.is_integer() else value
            goal.error = None
        except ValueError:
            goal.error, ok = "Zadej kladné číslo", False
        title.update()
        goal.update()
        if not ok:
            return
        _, kind, unit = next(t for t in types if t[0] == activity.value)
        s, n, _e = dates()
        new = api.create_challenge({
            "title": title.value.strip(), "description": (description.value or "").strip(),
            "kind": kind, "unit": unit, "goal_value": value, "start": s, "days": n,
            "invited": [b.label for b in boxes if b.value], "public": public.value,
        })
        go("challenges", challenge_id=new["id"])

    return ft.Column([
        ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=C.INK, on_click=lambda e: go("challenges")),
                ft.Text("Zpět", size=14, color=C.MUTED)], spacing=0),
        page_title("Nová challenge", "Vytvoř výzvu pro sebe a kamarády"),
        title, description, activity, goal,
        ft.Row([start, length], spacing=10),
        period,
        section_title("Pozvat kamarády"),
        card(ft.Column(boxes, spacing=2), padding=12),
        card(public, padding=12),
        ft.Button("Vytvořit challenge", icon=ft.Icons.CHECK, height=50, on_click=create,
                  style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                       shape=ft.RoundedRectangleBorder(radius=14))),
        ft.TextButton("Zrušit", on_click=lambda e: go("challenges"), style=ft.ButtonStyle(color=C.MUTED)),
        ft.Container(height=16),
    ], spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)